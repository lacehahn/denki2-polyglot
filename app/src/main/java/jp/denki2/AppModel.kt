package jp.denki2

import android.app.Application
import androidx.compose.runtime.*
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import androidx.room.Room
import kotlinx.coroutines.*
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock

class AppModel(app: Application): AndroidViewModel(app) {
    val db=Room.databaseBuilder(app,DenkiDatabase::class.java,"denki2.db").addMigrations(MIGRATION_1_2,MIGRATION_2_3,MIGRATION_3_4,MIGRATION_4_5).build()
    private val repo=Repository(db)
    private val learningProgress=LearningProgress(app)
    var studied by mutableStateOf(learningProgress.studied)
        private set
    var lastStudiedAt by mutableLongStateOf(learningProgress.lastStudiedAt)
        private set
    var officialLinks by mutableStateOf(emptyList<OfficialLink>())
        private set
    private val zhSettings=ZhSettings(app)
    var zhExpanded by mutableStateOf(zhSettings.expanded)
        private set
    fun toggleZh() {
        zhExpanded=!zhExpanded
        zhSettings.expanded=zhExpanded
    }
    /** "" = 原文のみ、それ以外は zh / vi / hi */
    var lang by mutableStateOf(zhSettings.lang)
        private set
    fun toggleLang(code: String) {
        lang = if (lang == code) "" else code
        zhSettings.lang = lang
    }
    /** 指定ポイントの指定言語の訳 (タイトル, 本文)。無ければ null。 */
    fun translationOf(id: String, code: String): Pair<String,String>? = when(code) {
        "zh" -> conceptsZh[id]?.let { it.titleZh to it.bodyZh }
        "vi" -> conceptsVi[id]?.let { it.title to it.body }
        "my" -> conceptsMy[id]?.let { it.title to it.body }
        "ne" -> conceptsNe[id]?.let { it.title to it.body }
        else -> null
    }
    private val lock=Mutex()
    var loading by mutableStateOf(true); var progress by mutableStateOf("初回データを準備中…")
    var error by mutableStateOf<String?>(null); var busy by mutableStateOf(false)
    var subjects by mutableStateOf(emptyList<Subject>()); var chapters by mutableStateOf(emptyList<Chapter>())
    var conceptNavigation by mutableStateOf(ConceptNavigation(emptyList(),emptyList(),emptyList()))
    var detailNavigation by mutableStateOf(ConceptNavigation(emptyList()))
    var favorites by mutableStateOf(emptyList<Favorite>())
    var fromFavorites by mutableStateOf(false)
    val favoriteConcepts: List<Concept> get() = favorites.mapNotNull { f -> concepts.find { it.id==f.conceptId } }
    fun isFavorite(id: String) = favorites.any { it.conceptId==id }
    var diagrams by mutableStateOf<ConceptDiagrams?>(null)
        private set
    var conceptsZh by mutableStateOf(emptyMap<String,ConceptZh>())
    var conceptsVi by mutableStateOf(emptyMap<String,ConceptVi>())
    var conceptsMy by mutableStateOf(emptyMap<String,ConceptMy>())
    var conceptsNe by mutableStateOf(emptyMap<String,ConceptNe>())
    var concepts by mutableStateOf(emptyList<Concept>()); var exams by mutableStateOf(emptyList<Exam>())
    var questions by mutableStateOf(emptyList<Question>()); var choices by mutableStateOf(emptyList<Choice>())
    var links by mutableStateOf(emptyList<QuestionConcept>()); var sources by mutableStateOf(emptyList<Source>())
    var wrong by mutableStateOf(emptyList<WrongAnswer>()); var history by mutableStateOf(emptyList<Attempt>())
    var active by mutableStateOf<Attempt?>(null)
    var screen by mutableStateOf("home"); var treePractice by mutableStateOf(false)
    var subjectId by mutableStateOf<String?>(null); var chapterId by mutableStateOf<String?>(null); var conceptId by mutableStateOf<String?>(null)
    var sessionQuestions by mutableStateOf(emptyList<Question>()); var position by mutableIntStateOf(0)
    var examAttempt by mutableStateOf<Attempt?>(null); var result by mutableStateOf<Attempt?>(null)
    var answers by mutableStateOf(emptyMap<String,Int>()); var checked by mutableStateOf(false)
    var returnScreen by mutableStateOf("tree"); var now by mutableLongStateOf(System.currentTimeMillis())
    var review by mutableStateOf(false)
    val remaining: Long get() { val a=active ?: return 0; val e=exams.find{it.id==a.examId} ?: return 0; return ((a.startedAt+e.durationSec*1000L-now+999)/1000).coerceAtLeast(0) }
    init {
        initialize()
        viewModelScope.launch {
            while(isActive) {
                delay(1000); now=System.currentTimeMillis()
                val a=active
                if(!loading && a!=null && remaining<=0) finish(a)
            }
        }
    }
    private fun work(block: suspend ()->Unit) { viewModelScope.launch {
        busy=true
        try { withContext(Dispatchers.IO) { lock.withLock { block() } } }
        catch(e: Exception) { error=e.message ?: e.javaClass.simpleName }
        finally { busy=false }
    } }
    fun initialize() { loading=true; error=null; work {
        Importer(db,getApplication<Application>().assets).run { progress=it }
        officialLinks=OfficialLinks.load(getApplication<Application>().assets)
        diagrams=ConceptDiagrams.load(getApplication<Application>().assets)
        val d=repo.dao
        subjects=d.allSubjects(); chapters=d.allChapters(); concepts=d.allConcepts(); exams=d.allExams()
        conceptsZh=d.allConceptsZh().associateBy { it.conceptId }
        conceptsVi=d.allConceptsVi().associateBy { it.conceptId }
        conceptsMy=d.allConceptsMy().associateBy { it.conceptId }
        conceptsNe=d.allConceptsNe().associateBy { it.conceptId }
        conceptNavigation=ConceptNavigation(subjects,chapters,concepts)
        questions=d.allQuestions(); choices=d.allChoices(); links=d.allLinks(); sources=d.allSources()
        refresh(); active=d.active(); loading=false
    } }
    private fun refresh() { favorites=repo.dao.favorites(); wrong=repo.dao.wrongAnswers(); history=repo.dao.history() }
    fun openTree(practice: Boolean) { fromFavorites=false; detailNavigation=conceptNavigation; treePractice=practice; subjectId=null; chapterId=null; conceptId=null; screen="tree" }
    fun back() {
        when(screen) {
            "tree" -> when { conceptId!=null && fromFavorites -> { conceptId=null; screen="favorites" }; conceptId!=null -> conceptId=null; chapterId!=null -> chapterId=null; subjectId!=null -> subjectId=null; else -> screen="home" }
            "question" -> screen=if(review) "result" else if(examAttempt!=null) "home" else returnScreen
            "result" -> screen="home"
            else -> screen="home"
        }
    }
    fun openFavorites() { conceptId=null; screen="favorites" }
    fun openFavorite(c: Concept) {
        fromFavorites=true; treePractice=false
        // Snapshot the opening context, including while practicing or un-starring this point.
        detailNavigation=ConceptNavigation(favoriteConcepts.toList())
        openConcept(c); screen="tree"
    }
    fun toggleFavorite(id: String) {
        val row=if(isFavorite(id)) null else Favorite(id,
            maxOf(System.currentTimeMillis(), (favorites.maxOfOrNull { it.createdAt } ?: 0L)+1))
        favorites=if(row==null) favorites.filterNot { it.conceptId==id } else listOf(row)+favorites
        work {
            try { repo.setFavorite(id,row) }
            catch(e: Exception) { favorites=repo.dao.favorites(); throw e }
        }
    }
    fun openConcept(c: Concept) {
        learningProgress.record(c.id)
        studied=learningProgress.studied
        lastStudiedAt=learningProgress.lastStudiedAt
        val chapter=chapters.first{it.id==c.chapterId}
        subjectId=chapter.subjectId; chapterId=chapter.id; conceptId=c.id
    }
    fun moveConcept(delta: Int) {
        val id=conceptId ?: return
        val target=when(delta) {
            -1 -> detailNavigation.previous(id)
            1 -> detailNavigation.next(id)
            else -> null
        }
        target?.let { openConcept(it) }
    }
    fun related(c: String)=questions.filter { q -> links.any { it.questionId==q.id && it.conceptId==c } }
    fun practice(list: List<Question>, back: String) {
        if(list.isEmpty()) return
        sessionQuestions=list; position=0; answers=emptyMap(); checked=false; examAttempt=null; review=false; returnScreen=back; screen="question"
    }
    fun start(exam: Exam) { if(questions.none { it.examId==exam.id }) return; work {
        val a=repo.dao.active() ?: repo.start(exam)
        openExam(a)
    } }
    fun resume() { active?.let { a -> work { openExam(a) } } }
    private fun openExam(a: Attempt) {
        active=a; examAttempt=a; sessionQuestions=questions.filter{it.examId==a.examId}.sortedBy{it.number}
        answers=repo.dao.answers(a.id).associate{it.questionId to it.choiceIndex}
        position=sessionQuestions.indexOfFirst{it.id !in answers}.let{if(it<0) 0 else it}
        checked=false; review=false; screen="question"; now=System.currentTimeMillis()
    }
    fun choose(q: Question, index: Int) {
        if(review || checked) return
        if(examAttempt!=null) {
            val a=examAttempt!!
            work { if(repo.dao.attempt(a.id).finishedAt==null) { repo.save(a,q,index); answers=answers+(q.id to index) } }
        } else answers=answers+(q.id to index)
    }
    fun check() {
        val q=sessionQuestions[position]; val answer=answers[q.id] ?: return
        work { if(!checked) { repo.practice(q,answer); checked=true; refresh() } }
    }
    fun next(delta: Int) { if(sessionQuestions.isEmpty()) return; position=(position+delta).coerceIn(0,sessionQuestions.lastIndex); checked=false }
    fun finish(a: Attempt?=examAttempt) {
        a ?: return
        work {
            val qs=questions.filter{it.examId==a.examId}.sortedBy{it.number}
            val e=exams.first{it.id==a.examId}
            result=repo.finish(a,qs,e.passScore); active=null; examAttempt=result
            sessionQuestions=qs; answers=repo.dao.answers(a.id).associate{it.questionId to it.choiceIndex}
            refresh(); screen="result"
        }
    }
    fun showResult(a: Attempt) { work {
        result=a; examAttempt=a; sessionQuestions=questions.filter{it.examId==a.examId}.sortedBy{it.number}
        answers=repo.dao.answers(a.id).associate{it.questionId to it.choiceIndex}; screen="result"
    } }
    fun reviewAt(i: Int) { position=i; review=true; screen="question" }
}

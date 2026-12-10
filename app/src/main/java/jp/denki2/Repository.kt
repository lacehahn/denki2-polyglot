package jp.denki2

import android.content.res.AssetManager
import org.json.JSONArray
import org.json.JSONObject

fun JSONArray.strings() = (0 until length()).map { getString(it) }
fun JSONObject.optional(key: String): String? = if (isNull(key)) null else getString(key)
fun assetPath(path: String) = if (path.startsWith("diagrams/")) path else path.replace(Regex("\\.(png|jpg|jpeg)$"), ".webp")

class Importer(private val db: DenkiDatabase, private val assets: AssetManager) {
    fun run(progress: (String) -> Unit = {}) {
        importBase(progress)
        // Translation importers each keep their own marker, so an already
        // initialized database still receives newly added languages.
        if (db.dao().importStateZh() == null) {
            progress("中文の学習データを読み込み中…")
            val json=JSONObject(assets.open("concepts_zh.json").bufferedReader().use { it.readText() })
            val rows=json.keys().asSequence().map { id ->
                val c=json.getJSONObject(id)
                ConceptZh(id,c.getString("title_zh"),c.getString("body_zh"))
            }.toList()
            db.runInTransaction {
                val dao=db.dao()
                if (dao.importStateZh()==null) {
                    dao.conceptsZh(rows)
                    dao.imported(ImportState(id=2,version=1))
                }
            }
        }
        importViMyNe(progress)
        progress("取り込み完了：132 ポイント")
    }

    /** Vietnamese / Hindi translations generated from the local Qwen model. */
    private fun importViMyNe(progress: (String) -> Unit) {
        val dao = db.dao()
        if (dao.importStateMyNe() != null) return
        progress("ベトナム語・ミャンマー語・ネパール語を読み込み中…")
        // 言語ファイルは独立して任意。欠けていても他の言語は使えるようにする。
        fun load(name: String): JSONObject? = try {
            JSONObject(assets.open(name).bufferedReader().use { it.readText() })
        } catch (_: Exception) { null }
        val viJson = load("concepts_vi.json")
        val myJson = load("concepts_my.json")
        val neJson = load("concepts_ne.json")
        val vi = viJson?.keys()?.asSequence()?.map { id ->
            val c = viJson.getJSONObject(id); ConceptVi(id, c.getString("title"), c.getString("body"))
        }?.toList().orEmpty()
        val my = myJson?.keys()?.asSequence()?.map { id ->
            val c = myJson.getJSONObject(id); ConceptMy(id, c.getString("title"), c.getString("body"))
        }?.toList().orEmpty()
        val ne = neJson?.keys()?.asSequence()?.map { id ->
            val c = neJson.getJSONObject(id); ConceptNe(id, c.getString("title"), c.getString("body"))
        }?.toList().orEmpty()
        if (vi.isEmpty() && my.isEmpty() && ne.isEmpty()) return
        db.runInTransaction {
            if (dao.importStateMyNe() == null) {
                if (vi.isNotEmpty()) dao.conceptsVi(vi)
                if (my.isNotEmpty()) dao.conceptsMy(my)
                if (ne.isNotEmpty()) dao.conceptsNe(ne)
                dao.imported(ImportState(id = 4, version = 1))
            }
        }
    }
    private fun importBase(progress: (String) -> Unit) {
        if (db.dao().importState()?.version == 1) { progress("取り込み済み"); return }
        fun load(name: String) = JSONObject(assets.open("data/$name.json").bufferedReader().use { it.readText() })
        progress("学習データを読み込み中…")
        val subjects = mutableListOf<Subject>(); val chapters = mutableListOf<Chapter>(); val concepts = mutableListOf<Concept>()
        val tree=load("concepts").getJSONArray("subjects")
        for (i in 0 until tree.length()) {
            val s=tree.getJSONObject(i); subjects += Subject(s.getString("id"),s.getString("name"))
            val cs=s.getJSONArray("chapters")
            for (j in 0 until cs.length()) {
                val ch=cs.getJSONObject(j); chapters += Chapter(ch.getString("id"),s.getString("id"),ch.getString("name"),j)
                val points=ch.getJSONArray("concepts")
                for (k in 0 until points.length()) { val c=points.getJSONObject(k); concepts += Concept(c.getString("id"),ch.getString("id"),c.getString("title"),c.getString("body"),c.getJSONArray("formulas").toString(),c.getJSONArray("tags").toString()) }
            }
        }
        val ss=load("sources").getJSONArray("sources")
        val sources=(0 until ss.length()).map { val s=ss.getJSONObject(it); Source(s.getString("id"),s.optString("title",s.getString("id")),s.getString("url")) }
        require(subjects.size==7 && chapters.size==22 && concepts.size==132) { "データ件数が想定と一致しません" }
        progress("132 ポイントをデータベースへ登録中…")
        db.runInTransaction {
            val dao=db.dao()
            // Marker is committed in the same transaction: a failed import leaves no partial rows.
            if (dao.importState()==null) {
                dao.subjects(subjects); dao.chapters(chapters); dao.concepts(concepts)
                dao.sources(sources); dao.imported(ImportState(version=1))
            }
        }
        progress("取り込み完了：132 ポイント")
    }
}

data class Grade(val score: Int, val passed: Boolean)
object Scoring {
    fun grade(questions: List<Question>, answers: Map<String,Int>, passScore: Int=60): Grade {
        val score=questions.count { answers[it.id]==it.answer }*2
        return Grade(score, score>=passScore)
    }
}
class Repository(val db: DenkiDatabase) {
    val dao get() = db.dao()
    fun setFavorite(id: String, row: Favorite?) {
        if(row==null) dao.removeFavorite(id) else {
            require(row.conceptId==id)
            dao.saveFavorite(row)
        }
    }
    fun toggleFavorite(id: String, now: Long=System.currentTimeMillis()) {
        db.runInTransaction {
            val rows=dao.favorites()
            setFavorite(id,if(rows.any { it.conceptId==id }) null else
                Favorite(id,maxOf(now,(rows.maxOfOrNull { it.createdAt } ?: 0L)+1)))
        }
    }
    fun start(exam: Exam): Attempt {
        val row=Attempt(examId=exam.id,startedAt=System.currentTimeMillis())
        return row.copy(id=dao.insertAttempt(row))
    }
    fun save(attempt: Attempt, q: Question, choice: Int) {
        require(choice in 0..3)
        db.runInTransaction { if(dao.attempt(attempt.id).finishedAt==null) dao.answer(AttemptAnswer(attempt.id,q.id,choice,choice==q.answer)) }
    }
    fun finish(attempt: Attempt, questions: List<Question>, passScore: Int): Attempt {
        var result=attempt
        db.runInTransaction {
            val current=dao.attempt(attempt.id)
            if(current.finishedAt!=null) { result=current; return@runInTransaction }
            val answers=dao.answers(attempt.id).associate { it.questionId to it.choiceIndex }
            val grade=Scoring.grade(questions,answers,passScore)
            val now=System.currentTimeMillis()
            questions.forEach { q ->
                val correct=answers[q.id]==q.answer
                dao.answer(AttemptAnswer(attempt.id,q.id,answers[q.id] ?: -1,correct))
                if(!correct) dao.recordWrong(q.id,now)
            }
            result=current.copy(finishedAt=now,score=grade.score,passed=grade.passed)
            dao.updateAttempt(result)
        }
        return result
    }
    fun practice(q: Question, choice: Int) {
        require(choice in 0..3)
        db.runInTransaction {
            val now=System.currentTimeMillis()
            val id=dao.insertAttempt(Attempt(examId=null,startedAt=now,finishedAt=now,score=if(choice==q.answer) 2 else 0,passed=null))
            dao.answer(AttemptAnswer(id,q.id,choice,choice==q.answer))
            if(choice!=q.answer) dao.recordWrong(q.id,now)
        }
    }
}

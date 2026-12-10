package jp.denki2

import androidx.room.*
import androidx.room.migration.Migration
import androidx.sqlite.db.SupportSQLiteDatabase

@Entity data class Subject(@PrimaryKey val id: String, val name: String)
@Entity(indices=[Index("subjectId")], foreignKeys=[ForeignKey(entity=Subject::class,parentColumns=["id"],childColumns=["subjectId"])])
data class Chapter(@PrimaryKey val id: String, val subjectId: String, val name: String, val order: Int)
@Entity(indices=[Index("chapterId")], foreignKeys=[ForeignKey(entity=Chapter::class,parentColumns=["id"],childColumns=["chapterId"])])
data class Concept(@PrimaryKey val id: String, val chapterId: String, val title: String, val body: String, val formulas: String, val tags: String)
@Entity(tableName="concept_zh")
data class ConceptZh(@PrimaryKey val conceptId: String, val titleZh: String, val bodyZh: String)
@Entity(tableName="concept_vi")
data class ConceptVi(@PrimaryKey val conceptId: String, val title: String, val body: String)
@Entity(tableName="concept_my")
data class ConceptMy(@PrimaryKey val conceptId: String, val title: String, val body: String)
@Entity(tableName="concept_ne")
data class ConceptNe(@PrimaryKey val conceptId: String, val title: String, val body: String)
@Entity data class Exam(@PrimaryKey val id: String, val year: Int, val session: String, val variant: String?, val questionCount: Int, val durationSec: Int, val passScore: Int) {
    fun label() = "${year}年${session}${variant?.let { "・$it" } ?: ""}"
}
@Entity(indices=[Index("examId"), Index("subject")], foreignKeys=[ForeignKey(entity=Exam::class,parentColumns=["id"],childColumns=["examId"]), ForeignKey(entity=Subject::class,parentColumns=["id"],childColumns=["subject"])])
data class Question(@PrimaryKey val id: String, val examId: String, val number: Int, val subject: String, val stem: String, val figure: String, val textQuality: String, val answer: Int,
    val contextFigures: String, val explanation: String?, val sourceId: String, val answerSourceId: String, val sourcePage: Int)
@Entity(primaryKeys=["questionId","index"], foreignKeys=[ForeignKey(entity=Question::class,parentColumns=["id"],childColumns=["questionId"])])
data class Choice(val questionId: String, val index: Int, val text: String, val figure: String?)
@Entity(primaryKeys=["questionId","conceptId"], indices=[Index("conceptId")], foreignKeys=[ForeignKey(entity=Question::class,parentColumns=["id"],childColumns=["questionId"]), ForeignKey(entity=Concept::class,parentColumns=["id"],childColumns=["conceptId"])])
data class QuestionConcept(val questionId: String, val conceptId: String)
@Entity(indices=[Index("examId")], foreignKeys=[ForeignKey(entity=Exam::class,parentColumns=["id"],childColumns=["examId"])])
data class Attempt(@PrimaryKey(autoGenerate=true) val id: Long=0, val examId: String?, val startedAt: Long, val finishedAt: Long?=null, val score: Int?=null, val passed: Boolean?=null)
@Entity(primaryKeys=["attemptId","questionId"], indices=[Index("questionId")], foreignKeys=[ForeignKey(entity=Attempt::class,parentColumns=["id"],childColumns=["attemptId"]), ForeignKey(entity=Question::class,parentColumns=["id"],childColumns=["questionId"])])
data class AttemptAnswer(val attemptId: Long, val questionId: String, val choiceIndex: Int, val correct: Boolean)
@Entity(foreignKeys=[ForeignKey(entity=Question::class,parentColumns=["id"],childColumns=["questionId"])])
data class WrongAnswer(@PrimaryKey val questionId: String, val lastWrongAt: Long, val wrongCount: Int)
@Entity data class Source(@PrimaryKey val id: String, val title: String, val url: String)
@Entity(tableName="favorites")
data class Favorite(@PrimaryKey val conceptId: String, val createdAt: Long)

val MIGRATION_1_2 = object : Migration(1, 2) {
    override fun migrate(db: SupportSQLiteDatabase) {
        db.execSQL("CREATE TABLE IF NOT EXISTS `favorites` (`conceptId` TEXT NOT NULL, `createdAt` INTEGER NOT NULL, PRIMARY KEY(`conceptId`))")
    }
}

val MIGRATION_2_3 = object : Migration(2, 3) {
    override fun migrate(db: SupportSQLiteDatabase) {
        db.execSQL("CREATE TABLE IF NOT EXISTS `concept_zh` (`conceptId` TEXT NOT NULL, `titleZh` TEXT NOT NULL, `bodyZh` TEXT NOT NULL, PRIMARY KEY(`conceptId`))")
    }
}

val MIGRATION_3_4 = object : Migration(3, 4) {
    override fun migrate(db: SupportSQLiteDatabase) {
        db.execSQL("CREATE TABLE IF NOT EXISTS `concept_vi` (`conceptId` TEXT NOT NULL, `title` TEXT NOT NULL, `body` TEXT NOT NULL, PRIMARY KEY(`conceptId`))")
        db.execSQL("CREATE TABLE IF NOT EXISTS `concept_hi` (`conceptId` TEXT NOT NULL, `title` TEXT NOT NULL, `body` TEXT NOT NULL, PRIMARY KEY(`conceptId`))")
    }
}

/** ヒンディー語を外し、ミャンマー語・ネパール語を追加する。 */
val MIGRATION_4_5 = object : Migration(4, 5) {
    override fun migrate(db: SupportSQLiteDatabase) {
        db.execSQL("CREATE TABLE IF NOT EXISTS `concept_my` (`conceptId` TEXT NOT NULL, `title` TEXT NOT NULL, `body` TEXT NOT NULL, PRIMARY KEY(`conceptId`))")
        db.execSQL("CREATE TABLE IF NOT EXISTS `concept_ne` (`conceptId` TEXT NOT NULL, `title` TEXT NOT NULL, `body` TEXT NOT NULL, PRIMARY KEY(`conceptId`))")
        db.execSQL("DROP TABLE IF EXISTS `concept_hi`")
    }
}

@Entity data class ImportState(@PrimaryKey val id: Int=1, val version: Int)

@Dao interface DenkiDao {
    @Insert(onConflict=OnConflictStrategy.REPLACE) fun conceptsZh(rows: List<ConceptZh>)
    @Query("SELECT * FROM concept_zh ORDER BY conceptId") fun allConceptsZh(): List<ConceptZh>
    @Query("SELECT * FROM concept_zh WHERE conceptId=:id") fun conceptZh(id: String): ConceptZh?
    @Insert(onConflict=OnConflictStrategy.REPLACE) fun conceptsVi(rows: List<ConceptVi>)
    @Query("SELECT * FROM concept_vi ORDER BY conceptId") fun allConceptsVi(): List<ConceptVi>
    @Insert(onConflict=OnConflictStrategy.REPLACE) fun conceptsMy(rows: List<ConceptMy>)
    @Query("SELECT * FROM concept_my ORDER BY conceptId") fun allConceptsMy(): List<ConceptMy>
    @Insert(onConflict=OnConflictStrategy.REPLACE) fun conceptsNe(rows: List<ConceptNe>)
    @Query("SELECT * FROM concept_ne ORDER BY conceptId") fun allConceptsNe(): List<ConceptNe>
    @Query("SELECT * FROM ImportState WHERE id=3") fun importStateViHi(): ImportState?
    @Query("SELECT * FROM ImportState WHERE id=4") fun importStateMyNe(): ImportState?
    @Query("SELECT * FROM favorites ORDER BY createdAt DESC, conceptId") fun favorites(): List<Favorite>
    @Insert(onConflict=OnConflictStrategy.REPLACE) fun saveFavorite(row: Favorite)
    @Query("DELETE FROM favorites WHERE conceptId=:id") fun removeFavorite(id: String)
    @Insert fun subjects(rows: List<Subject>)
    @Insert fun chapters(rows: List<Chapter>)
    @Insert fun concepts(rows: List<Concept>)
    @Insert fun exams(rows: List<Exam>)
    @Insert fun questions(rows: List<Question>)
    @Insert fun choices(rows: List<Choice>)
    @Insert fun links(rows: List<QuestionConcept>)
    @Insert fun sources(rows: List<Source>)
    @Insert fun imported(row: ImportState)
    @Query("SELECT * FROM ImportState WHERE id=2") fun importStateZh(): ImportState?
    @Query("SELECT * FROM ImportState WHERE id=1") fun importState(): ImportState?
    @Query("SELECT * FROM Subject ORDER BY rowid") fun allSubjects(): List<Subject>
    @Query("SELECT * FROM Chapter ORDER BY `order`") fun allChapters(): List<Chapter>
    @Query("SELECT * FROM Concept ORDER BY rowid") fun allConcepts(): List<Concept>
    @Query("SELECT * FROM Exam ORDER BY year DESC, session DESC, variant") fun allExams(): List<Exam>
    @Query("SELECT * FROM Question ORDER BY examId DESC, number") fun allQuestions(): List<Question>
    @Query("SELECT * FROM Choice ORDER BY questionId, `index`") fun allChoices(): List<Choice>
    @Query("SELECT * FROM QuestionConcept") fun allLinks(): List<QuestionConcept>
    @Query("SELECT * FROM Source") fun allSources(): List<Source>
    @Query("SELECT * FROM WrongAnswer ORDER BY lastWrongAt DESC") fun wrongAnswers(): List<WrongAnswer>
    @Query("SELECT * FROM Attempt WHERE finishedAt IS NOT NULL AND examId IS NOT NULL ORDER BY finishedAt DESC") fun history(): List<Attempt>
    @Query("SELECT * FROM Attempt WHERE finishedAt IS NULL AND examId IS NOT NULL ORDER BY startedAt DESC LIMIT 1") fun active(): Attempt?
    @Query("SELECT * FROM Attempt WHERE id=:id") fun attempt(id: Long): Attempt
    @Query("SELECT * FROM AttemptAnswer WHERE attemptId=:id") fun answers(id: Long): List<AttemptAnswer>
    @Insert fun insertAttempt(row: Attempt): Long
    @Update fun updateAttempt(row: Attempt)
    @Insert(onConflict=OnConflictStrategy.REPLACE) fun answer(row: AttemptAnswer)
    @Insert(onConflict=OnConflictStrategy.IGNORE) fun insertWrong(row: WrongAnswer): Long
    @Query("UPDATE WrongAnswer SET lastWrongAt=:now, wrongCount=wrongCount+1 WHERE questionId=:id") fun incrementWrong(id: String, now: Long)
    @Transaction fun recordWrong(id: String, now: Long) {
        // INSERT OR IGNORE works with the SQLite version bundled in Android 8 (API 26).
        if (insertWrong(WrongAnswer(id,now,1)) == -1L) incrementWrong(id,now)
    }
}

@Database(entities=[Subject::class,Chapter::class,Concept::class,Exam::class,Question::class,Choice::class,QuestionConcept::class,Attempt::class,AttemptAnswer::class,WrongAnswer::class,Source::class,ImportState::class,Favorite::class,ConceptZh::class,ConceptVi::class,ConceptMy::class,ConceptNe::class],version=5,exportSchema=true)
abstract class DenkiDatabase: RoomDatabase() { abstract fun dao(): DenkiDao }

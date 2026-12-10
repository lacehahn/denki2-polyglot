package jp.denki2

import android.content.Context
import androidx.room.Room
import androidx.test.core.app.ApplicationProvider
import org.junit.*
import org.junit.Assert.*
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.json.JSONArray
import java.io.IOException

@RunWith(RobolectricTestRunner::class)
@Config(sdk=[26,35])
class RepositoryTest {
    private lateinit var db: DenkiDatabase
    private lateinit var context: Context
    private lateinit var repo: Repository
    @Before fun setup() {
        context=ApplicationProvider.getApplicationContext()
        db=Room.inMemoryDatabaseBuilder(context,DenkiDatabase::class.java).allowMainThreadQueries().build()
        repo=Repository(db)
        Importer(db,context.assets).run()
    }
    @After fun close() {db.close()}
    @Test fun importCountsReferencesAndIdempotency() {
        Importer(db,context.assets).run()
        val d=db.dao()
        assertEquals(7,d.allSubjects().size); assertEquals(22,d.allChapters().size)
        assertEquals(132,d.allConcepts().size); assertTrue(d.allExams().isEmpty())
        assertTrue(d.allQuestions().isEmpty()); assertTrue(d.allChoices().isEmpty()); assertTrue(d.allLinks().isEmpty())
        assertEquals(1,d.importState()!!.version)
        d.allExams().forEach { e -> assertEquals(e.questionCount,d.allQuestions().count{it.examId==e.id}); assertEquals(7200,e.durationSec) }
        assertTrue(d.allLinks().all{ l -> d.allQuestions().any{it.id==l.questionId} && d.allConcepts().any{it.id==l.conceptId} })
        assertTrue(d.allLinks().isEmpty())
        d.allQuestions().forEach {q ->
            assertNotNull(d.allSources().find{it.id==q.sourceId})
            (listOf(q.figure)+JSONArray(q.contextFigures).strings()).forEach {context.assets.open(assetPath(it)).close()}
        }
        d.allChoices().forEach{it.figure?.let{p->context.assets.open(assetPath(p)).close()}}
    }
    private fun navigation(): ConceptNavigation {
        val d=db.dao()
        // Deliberately reverse chapter query results: order must be per subject.
        return ConceptNavigation(d.allSubjects(),d.allChapters().reversed(),d.allConcepts())
    }
    @Test fun conceptNavigationBoundaries() {
        val n=navigation()
        assertNull(n.previous(n.ordered.first().id))
        assertNull(n.next(n.ordered.last().id))
        n.ordered.zipWithNext().forEach { (a,b) ->
            assertEquals(b,n.next(a.id)); assertEquals(a,n.previous(b.id))
        }
    }
    @Test fun conceptNavigationCrossesChaptersAndSubjects() {
        val d=db.dao(); val n=navigation()
        val chapters=d.allSubjects().flatMap { s -> d.allChapters().filter{it.subjectId==s.id}.sortedBy{it.order} }
        chapters.zipWithNext().forEach { (a,b) ->
            val last=d.allConcepts().last{it.chapterId==a.id}
            val first=d.allConcepts().first{it.chapterId==b.id}
            assertEquals(first,n.next(last.id)); assertEquals(last,n.previous(first.id))
        }
    }
    @Test fun conceptNavigationContains132InSourceTreeOrder() {
        val n=navigation()
        val tree=org.json.JSONObject(context.assets.open("data/concepts.json").bufferedReader().use{it.readText()}).getJSONArray("subjects")
        val expected=mutableListOf<String>()
        for(i in 0 until tree.length()) {
            val chapters=tree.getJSONObject(i).getJSONArray("chapters")
            for(j in 0 until chapters.length()) {
                val concepts=chapters.getJSONObject(j).getJSONArray("concepts")
                for(k in 0 until concepts.length()) expected+=concepts.getJSONObject(k).getString("id")
            }
        }
        assertEquals(132,n.ordered.size)
        assertEquals(132,n.ordered.map{it.id}.distinct().size)
        assertEquals(expected,n.ordered.map{it.id})
        assertEquals(0,n.indexOf(expected.first())); assertEquals(131,n.indexOf(expected.last()))
    }
    // 公開版では公式問題を同梱しないため、実問題を必要とする passBoundaryAndUnanswered は削除。

    // 公開版では公式問題を同梱しないため、実問題を必要とする wrongNotebookCountsPracticeAndRetainsAfterCorrect は削除。

    // 公開版では公式問題を同梱しないため、実問題を必要とする examPersistsChangesAndFinishIsIdempotent は削除。

    @Test fun transactionFailureRollsBackAllRows() {
        // Exercise the same Room transaction boundary used by the importer.
        val fresh=Room.inMemoryDatabaseBuilder(context,DenkiDatabase::class.java).allowMainThreadQueries().build()
        try {
            try { fresh.runInTransaction { fresh.dao().subjects(listOf(Subject("test","テスト"))); throw IOException("injected failure") } } catch(_: IOException) {}
            assertTrue(fresh.dao().allSubjects().isEmpty()); assertNull(fresh.dao().importState())
            Importer(fresh,context.assets).run()
            assertEquals(132,fresh.dao().allConcepts().size)
            assertTrue(fresh.dao().allQuestions().isEmpty())
        } finally { fresh.close() }
    }
    @Test fun favoriteAddAndToggleOff() {
        val id=db.dao().allConcepts().first().id
        repo.toggleFavorite(id,100)
        assertEquals(listOf(Favorite(id,100)),db.dao().favorites())
        assertEquals(1,db.dao().favorites().size)
        repo.toggleFavorite(id,200)
        assertTrue(db.dao().favorites().isEmpty())
        assertEquals(0,db.dao().favorites().size)
    }
    @Test fun favoritesNewestFirstIncludingRapidSavesAndResave() {
        val ids=db.dao().allConcepts().take(3).map{it.id}
        ids.forEach {repo.toggleFavorite(it,100)}
        assertEquals(ids.reversed(),db.dao().favorites().map{it.conceptId})
        repo.toggleFavorite(ids.first(),100)
        repo.toggleFavorite(ids.first(),100)
        assertEquals(ids.first(),db.dao().favorites().first().conceptId)
    }
    @Test fun favoriteNavigationUsesOpeningOrderAndStopsAtEnds() {
        val points=navigation().ordered
        val selected=listOf(points[90],points[10],points[50])
        val n=ConceptNavigation(selected)
        assertEquals(selected,n.ordered)
        assertEquals(1,n.indexOf(selected[1].id))
        assertEquals(selected[0],n.previous(selected[1].id))
        assertEquals(selected[2],n.next(selected[1].id))
        assertNull(n.previous(selected.first().id)); assertNull(n.next(selected.last().id))
        assertEquals(132,navigation().ordered.size)
        val single=ConceptNavigation(selected.take(1))
        assertNull(single.previous(selected.first().id)); assertNull(single.next(selected.first().id))
    }
    @Test fun chineseExpansionDefaultAndPersistence() {
        context.getSharedPreferences("display_settings",Context.MODE_PRIVATE).edit().clear().commit()
        assertFalse(ZhSettings(context).expanded)
        ZhSettings(context).expanded=true
        assertTrue(ZhSettings(context).expanded)
        ZhSettings(context).expanded=false
        assertFalse(ZhSettings(context).expanded)
    }
    @Test fun chineseImportCountsReferencesAndIdempotency() {
        val d=db.dao()
        assertEquals(132,d.allConceptsZh().size)
        assertEquals(d.allConcepts().map { it.id }.toSet(),d.allConceptsZh().map { it.conceptId }.toSet())
        val expected=d.allConceptsZh()
        Importer(db,context.assets).run()
        assertEquals(expected,d.allConceptsZh())
        assertEquals(1,d.importStateZh()!!.version)
    }
    @Test fun chineseTranslationExistsOrIsAbsent() {
        val zh=db.dao().conceptZh("ohm-basic")
        assertNotNull(zh)
        assertTrue(zh!!.titleZh.isNotBlank())
        assertTrue(zh.bodyZh.isNotBlank())
        assertNull(db.dao().conceptZh("future-untranslated-concept"))
    }
    @Test fun migrationFromActualV1SchemaPreservesEveryExistingRow() = migrationPreservesEveryExistingRow(1)
    @Test fun migrationFromActualV2SchemaPreservesEveryExistingRow() = migrationPreservesEveryExistingRow(2)
    private fun migrationPreservesEveryExistingRow(version: Int) {
        // 公開版の旧スキーマ移行は問題テーブルが空の状態で検証する。
        val d=db.dao()
        repo.toggleFavorite(d.allConcepts().first().id,123)
        db.openHelper.writableDatabase.execSQL("DELETE FROM ImportState WHERE id=2")
        db.openHelper.writableDatabase.execSQL("DELETE FROM ImportState WHERE id=3")
        db.openHelper.writableDatabase.execSQL("DELETE FROM ImportState WHERE id=4")
        val schema=org.json.JSONObject(java.io.File("schemas/jp.denki2.DenkiDatabase/$version.json").readText())
            .getJSONObject("database").getJSONArray("entities")
        val name="migration-test.db"
        context.deleteDatabase(name)
        val legacy=android.database.sqlite.SQLiteDatabase.openOrCreateDatabase(context.getDatabasePath(name),null)
        val tables=(0 until schema.length()).map{schema.getJSONObject(it).getString("tableName")}
        try {
            for(i in 0 until schema.length()) {
                val entity=schema.getJSONObject(i)
                val table=entity.getString("tableName")
                legacy.execSQL(entity.getString("createSql").replace("\${TABLE_NAME}",table))
                val indices=entity.optJSONArray("indices") ?: JSONArray()
                for(j in 0 until indices.length())
                    legacy.execSQL(indices.getJSONObject(j).getString("createSql").replace("\${TABLE_NAME}",table))
                db.openHelper.writableDatabase.query("SELECT * FROM `$table`").use { cursor ->
                    while(cursor.moveToNext()) {
                        val values=android.content.ContentValues()
                        android.database.DatabaseUtils.cursorRowToContentValues(cursor,values)
                        val keys=values.keySet().toList()
                        legacy.execSQL("INSERT INTO `$table` ("+keys.joinToString(","){"`$it`"}+") VALUES ("+keys.joinToString(","){"?"}+")",keys.map{values.get(it)}.toTypedArray())
                    }
                }
            }
            legacy.version=version
        } finally {legacy.close()}
        fun rows(database: androidx.sqlite.db.SupportSQLiteDatabase,table: String): List<List<String?>> =
            database.query("SELECT * FROM `$table` ORDER BY rowid").use { c ->
                buildList {while(c.moveToNext()) add((0 until c.columnCount).map{if(c.isNull(it)) null else c.getString(it)})}
            }
        val expected=tables.associateWith{rows(db.openHelper.writableDatabase,it)}
        val migrated=Room.databaseBuilder(context,DenkiDatabase::class.java,name)
            .addMigrations(MIGRATION_1_2,MIGRATION_2_3,MIGRATION_3_4,MIGRATION_4_5).allowMainThreadQueries().build()
        try {
            if(version==1) assertTrue(migrated.dao().favorites().isEmpty())
            else assertEquals(d.favorites(),migrated.dao().favorites())
            assertTrue(migrated.dao().allConceptsZh().isEmpty())
            tables.forEach {assertEquals(it,expected[it],rows(migrated.openHelper.writableDatabase,it))}
            migrated.dao().saveFavorite(Favorite(db.dao().allConcepts().first().id,123))
            assertEquals(1,migrated.dao().favorites().size)
            // CREATE TABLE IF NOT EXISTS can safely run again.
            MIGRATION_1_2.migrate(migrated.openHelper.writableDatabase)
            assertEquals(1,migrated.dao().favorites().size)
            MIGRATION_2_3.migrate(migrated.openHelper.writableDatabase)
            MIGRATION_3_4.migrate(migrated.openHelper.writableDatabase)
            MIGRATION_4_5.migrate(migrated.openHelper.writableDatabase)
            Importer(migrated,context.assets).run()
            Importer(migrated,context.assets).run()
            assertEquals(132,migrated.dao().allConceptsZh().size)
            assertEquals(132,migrated.dao().allConceptsVi().size)
            assertEquals(132,migrated.dao().allConceptsVi().size)
            assertEquals(132,migrated.dao().allConceptsMy().size)
            // The only new rows in old tables are the separate translation markers.
            migrated.openHelper.writableDatabase.execSQL("DELETE FROM ImportState WHERE id=2")
            migrated.openHelper.writableDatabase.execSQL("DELETE FROM ImportState WHERE id=3")
            migrated.openHelper.writableDatabase.execSQL("DELETE FROM ImportState WHERE id=4")
            tables.forEach {assertEquals(it,expected[it],rows(migrated.openHelper.writableDatabase,it))}
        } finally {migrated.close();context.deleteDatabase(name)}
    }

}

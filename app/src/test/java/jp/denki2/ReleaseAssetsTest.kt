package jp.denki2

import android.content.Context
import androidx.test.core.app.ApplicationProvider
import org.junit.Assert.*
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk=[26,35])
class ReleaseAssetsTest {
    private val context get() = ApplicationProvider.getApplicationContext<Context>()
    @Test fun officialLinksPointOnlyAtShikenCenterPages() {
        val links=OfficialLinks.load(context.assets)
        assertEquals(2,links.size)
        assertEquals(2,links.map { it.id }.toSet().size)
        links.forEach {
            assertTrue(it.url.startsWith("https://www.shiken.or.jp/"))
            assertTrue(it.label.isNotBlank())
            assertTrue(it.description.isNotBlank())
            // 年次別PDFを直接指さない：公式ページへのリンクのみ
            assertTrue(!it.url.endsWith(".pdf"))
        }
    }
    @Test fun noQuestionDataOrPdfsInAssetsOrSourceData() {
        fun walk(path: String): List<String> = context.assets.list(path)!!.flatMap { name ->
            val child=if(path.isEmpty()) name else "$path/$name"
            if(context.assets.list(child)!!.isNotEmpty()) walk(child) else listOf(child)
        }
        val files=walk("")
        assertFalse(files.any { it.contains("questions",true) || it.contains("figures/",true) || it.endsWith(".pdf",true) })
        assertFalse(context.assets.list("data")!!.contains("figures"))
        assertFalse(java.io.File("../data/questions.json").exists())
        assertFalse(java.io.File("../data/figures").exists())
    }
    @Test fun allThreeTranslationsLoad132Points() {
        for(lang in listOf("zh","vi","hi")) {
            val json=org.json.JSONObject(context.assets.open("concepts_$lang.json").bufferedReader().use { it.readText() })
            assertEquals(lang,132,json.length())
            json.keys().forEach { id ->
                val row=json.getJSONObject(id)
                assertTrue(row.getString(if(lang=="zh") "title_zh" else "title").isNotBlank())
                assertTrue(row.getString(if(lang=="zh") "body_zh" else "body").isNotBlank())
            }
        }
    }
    @Test fun learningProgressPersistsDistinctPointsAndLastDate() {
        context.getSharedPreferences("learning_progress",Context.MODE_PRIVATE).edit().clear().commit()
        LearningProgress(context).record("ohm-basic",100L)
        LearningProgress(context).record("ohm-basic",200L)
        val restored=LearningProgress(context)
        assertEquals(setOf("ohm-basic"),restored.studied)
        assertEquals(200L,restored.lastStudiedAt)
    }
    @Test fun officialPdfNavigationDelegatesActionView() {
        val url=OfficialLinks.load(context.assets).first().url
        val activity=org.robolectric.Robolectric.buildActivity(android.app.Activity::class.java).setup().get()
        openOfficialPdf(activity,url)
        val intent=org.robolectric.Shadows.shadowOf(activity).nextStartedActivity
        assertEquals(android.content.Intent.ACTION_VIEW,intent.action)
        assertEquals(url,intent.data.toString())
    }
}

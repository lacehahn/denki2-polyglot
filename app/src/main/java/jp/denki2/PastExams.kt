package jp.denki2

import android.content.Context
import android.content.Intent
import android.content.res.AssetManager
import android.net.Uri
import org.json.JSONArray

data class OfficialLink(val id: String, val label: String, val description: String, val url: String)

/** Official pages only. The app stores no exam question data whatsoever. */
object OfficialLinks {
    fun load(assets: AssetManager): List<OfficialLink> {
        val rows=JSONArray(assets.open("data/official_links.json").bufferedReader().use { it.readText() })
        return (0 until rows.length()).map { i ->
            val e=rows.getJSONObject(i)
            OfficialLink(e.getString("id"),e.getString("label"),e.getString("description"),e.getString("url")).also {
                require(it.url.startsWith("https://www.shiken.or.jp/"))
            }
        }
    }
}

/** Delegate navigation to an external viewer. Never fetch or store PDF bytes. */
fun openOfficialPdf(context: Context, url: String) {
    require(url.startsWith("https://www.shiken.or.jp/"))
    try {
        context.startActivity(Intent(Intent.ACTION_VIEW,Uri.parse(url)))
    } catch (_: android.content.ActivityNotFoundException) {
        android.widget.Toast.makeText(context,"リンクを開くブラウザまたはPDFビューアがありません。",android.widget.Toast.LENGTH_LONG).show()
    }
}

/** Personal learning records only; the Room schema stays at v4. */
class LearningProgress(context: Context) {
    private val prefs=context.getSharedPreferences("learning_progress",Context.MODE_PRIVATE)
    val studied: Set<String> get() = prefs.getStringSet("studied",emptySet())!!.toSet()
    val lastStudiedAt: Long get() = prefs.getLong("last_studied_at",0L)
    fun record(id: String, now: Long=System.currentTimeMillis()) {
        prefs.edit().putStringSet("studied",studied+id).putLong("last_studied_at",now).apply()
    }
}

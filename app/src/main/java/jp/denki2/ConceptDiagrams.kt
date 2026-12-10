package jp.denki2

import android.content.res.AssetManager
import android.graphics.BitmapFactory
import org.json.JSONObject

/** Optional learning illustrations; failures must never prevent studying a point. */
class ConceptDiagrams private constructor(val paths: Map<String, String>) {
    fun pathFor(conceptId: String): String? = paths[conceptId]

    companion object {
        fun load(assets: AssetManager): ConceptDiagrams {
            val paths = runCatching {
                val json = JSONObject(assets.open("diagrams/manifest.json").bufferedReader().use { it.readText() })
                json.keys().asSequence().mapNotNull { id ->
                    val file = json.optJSONObject(id)?.optString("file") ?: return@mapNotNull null
                    val name = file.removePrefix("data/diagrams/")
                    if (!name.endsWith(".png") || '/' in name || '\\' in name) return@mapNotNull null
                    id to "diagrams/$name"
                }.toMap()
            }.getOrDefault(emptyMap())
            return ConceptDiagrams(paths)
        }
    }
}

fun decodeAssetBitmap(assets: AssetManager, path: String) = runCatching {
    assets.open(assetPath(path)).use { BitmapFactory.decodeStream(it) }
}.getOrNull()

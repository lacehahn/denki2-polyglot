package jp.denki2

import android.content.Context
import androidx.test.core.app.ApplicationProvider
import org.junit.Assert.*
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.GraphicsMode
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk=[26,35])
@GraphicsMode(GraphicsMode.Mode.NATIVE)
class ConceptDiagramsTest {
    private val assets get() = ApplicationProvider.getApplicationContext<Context>().assets

    @Test fun manifestLoads72Entries() {
        val diagrams=ConceptDiagrams.load(assets)
        assertEquals(72,diagrams.paths.size)
        assertEquals(72,diagrams.paths.values.toSet().size)
    }
    @Test fun resolvesExistingAndAbsentConcepts() {
        val diagrams=ConceptDiagrams.load(assets)
        assertEquals("diagrams/multi-single.png",diagrams.pathFor("multi-single"))
        assertNull(diagrams.pathFor("ohm-basic"))
        assertNull(diagrams.pathFor("unknown-concept"))
        assertEquals("diagrams/multi-single.png",assetPath(diagrams.pathFor("multi-single")!!))
        assertEquals("data/figures/example.webp",assetPath("data/figures/example.png"))
    }
    @Test fun all72AssetsExistAndDecodeAtOriginalDimensions() {
        val json=org.json.JSONObject(assets.open("diagrams/manifest.json").bufferedReader().use { it.readText() })
        val diagrams=ConceptDiagrams.load(assets)
        assertEquals(diagrams.paths.values.map { it.substringAfter('/') }.toSet(),
            assets.list("diagrams")!!.filter { it.endsWith(".png") }.toSet())
        diagrams.paths.forEach { (id,path) ->
            val bitmap=decodeAssetBitmap(assets,path)
            assertNotNull(path,bitmap)
            bitmap!!
            assertEquals(path,1200,bitmap.width)
            assertEquals(path,json.getJSONObject(id).getInt("w"),bitmap.width)
            assertEquals(path,json.getJSONObject(id).getInt("h"),bitmap.height)
            bitmap.recycle()
        }
    }
    @Test fun missingOrUndecodableImagesReturnNull() {
        assertNull(decodeAssetBitmap(assets,"diagrams/missing.png"))
        assertNull(decodeAssetBitmap(assets,"diagrams/manifest.json"))
    }
}

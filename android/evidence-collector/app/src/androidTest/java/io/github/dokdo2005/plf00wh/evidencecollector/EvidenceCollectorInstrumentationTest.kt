package io.github.dokdo2005.plf00wh.evidencecollector

import android.content.Intent
import androidx.test.core.app.ActivityScenario
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.nio.charset.StandardCharsets

class EvidenceCollectorInstrumentationTest {
    @Test
    fun testLauncherActivityCanStartWithoutPermissions() {
        val target = InstrumentationRegistry.getInstrumentation().targetContext
        val launchIntent = target.packageManager.getLaunchIntentForPackage(target.packageName)
        assertNotNull("launcher intent", launchIntent)
        launchIntent!!.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
        ActivityScenario.launch<MainActivity>(launchIntent).use { scenario ->
            scenario.onActivity { activity -> assertNotNull(activity) }
        }
    }

    @Test
    fun testRuntimeCollectorsGenerateSyntheticAnalyzerInput() {
        val target = InstrumentationRegistry.getInstrumentation().targetContext
        val records = DeviceInfoCollectorBundle(target).collect()
        assertTrue("runtime collector returned evidence", records.isNotEmpty())
        assertTrue("runtime records satisfy privacy and allowlist validation", EvidenceValidator.validate(records).isEmpty())
        assertTrue(
            "privacy-sensitive key is rejected",
            EvidenceValidator.validate(listOf(EvidenceRecord("android.device_serial", "test-only"))).isNotEmpty(),
        )
        val document = EvidenceMapper.document(records)
        assertTrue(document.getBoolean("synthetic"))
        assertTrue(document.getString("schema_version") == "1.0")
        assertTrue(document.getString("export_kind") == "android_public_api")
        target.cacheDir.resolve("instrumentation-evidence.json").writeText(JsonExporter.pretty(document), StandardCharsets.UTF_8)
    }
}

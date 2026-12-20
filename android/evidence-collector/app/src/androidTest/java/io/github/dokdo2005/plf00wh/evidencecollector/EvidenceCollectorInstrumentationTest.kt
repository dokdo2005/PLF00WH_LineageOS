package io.github.dokdo2005.plf00wh.evidencecollector

import android.content.Intent
import androidx.test.core.app.ActivityScenario
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.Assert.assertNotNull
import org.junit.Test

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
}

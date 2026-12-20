package io.github.dokdo2005.plf00wh.evidencecollector

import org.junit.Test
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue

class EvidenceTest {
    @Test
    fun abiMappingKeepsProcessBitnessSeparate() {
        val records = listOf(
            EvidenceRecord("android.abi.supported", listOf("arm64-v8a", "armeabi-v7a")),
            EvidenceRecord("android.abi.supported_32_bit", listOf("armeabi-v7a")),
            EvidenceRecord("android.abi.supported_64_bit", listOf("arm64-v8a")),
            EvidenceRecord("android.process.is64_bit", false),
        )
        assertTrue(EvidenceValidator.validate(records).isEmpty())
        assertEquals(false, records.last().value)
    }

    @Test
    fun privacyAndUnknownKeysAreRejected() {
        val errors = EvidenceValidator.validate(listOf(EvidenceRecord("android.device_serial", "synthetic")))
        assertTrue(errors.any { it.contains("rejected") })
    }

    @Test
    fun jsonIsSyntheticAndSchemaCompatible() {
        val json = EvidenceMapper.document(listOf(EvidenceRecord("android.version.sdk_int", 30)))
        assertEquals("1.0", json.getString("schema_version"))
        assertTrue(json.getBoolean("synthetic"))
        assertEquals("android_public_api", json.getString("export_kind"))
        assertEquals("android.version.sdk_int", json.getJSONArray("evidence").getJSONObject(0).getString("key"))
    }
}

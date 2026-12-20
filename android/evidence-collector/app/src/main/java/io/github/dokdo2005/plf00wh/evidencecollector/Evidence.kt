package io.github.dokdo2005.plf00wh.evidencecollector

import org.json.JSONArray
import org.json.JSONObject

data class EvidenceRecord(
    val key: String,
    val value: Any?,
    val status: String = "Reported",
    val source: String = "Android public API",
    val limitations: List<String> = emptyList(),
    val applicableModel: String? = null,
    val applicableProfile: String? = null,
)

object EvidenceKeys {
    val allowlist = setOf(
        "android.build.model", "android.build.device", "android.build.product",
        "android.build.hardware", "android.build.board", "android.version.release",
        "android.version.sdk_int", "android.version.security_patch",
        "android.abi.supported", "android.abi.supported_32_bit",
        "android.abi.supported_64_bit", "android.process.is64_bit",
        "android.memory.total_bytes", "android.memory.available_bytes",
        "android.memory.low_ram_device", "android.storage.filesystem.total_bytes",
        "android.storage.filesystem.available_bytes", "android.graphics.gl.vendor",
        "android.graphics.gl.renderer", "android.graphics.gl.version",
        "android.display.width_px", "android.display.height_px",
        "android.display.density_dpi", "android.display.refresh_rate_hz",
        "android.display.supported_modes", "android.api.minimum_level",
        "android.feature.opengles", "android.feature.vulkan",
        "android.feature.touchscreen", "android.feature.multitouch",
        "android.feature.wifi", "android.feature.bluetooth",
        "android.feature.bluetooth_le", "android.feature.usb_host",
        "android.feature.usb_accessory", "android.feature.audio_output",
        "android.feature.accelerometer", "android.feature.gyroscope",
        "android.feature.light_sensor", "android.feature.proximity_sensor",
    )

    fun isAllowed(key: String): Boolean = key in allowlist
}

object PrivacyValidator {
    private val denied = listOf(
        "serial", "imei", "meid", "mac", "ssid", "bssid", "account", "token",
        "credential", "private_key", "certificate", "auth", "payment", "psam",
        "security_partition", "installed_app", "raw_log", "android_id", "ip_address",
    )

    fun validate(records: List<EvidenceRecord>): List<String> = records.mapNotNull { record ->
        val key = record.key.lowercase()
        when {
            !EvidenceKeys.isAllowed(record.key) -> "non-allowlisted key rejected: ${record.key}"
            denied.any(key::contains) -> "privacy-sensitive key rejected: ${record.key}"
            else -> null
        }
    }
}

object EvidenceValidator {
    fun validate(records: List<EvidenceRecord>): List<String> {
        val errors = PrivacyValidator.validate(records).toMutableList()
        records.forEachIndexed { index, record ->
            if (record.status !in setOf("Confirmed", "Reported", "Inferred", "Unknown")) {
                errors += "evidence[$index] has invalid status"
            }
        }
        return errors
    }
}

object EvidenceMapper {
    fun document(records: List<EvidenceRecord>): JSONObject {
        require(EvidenceValidator.validate(records).isEmpty())
        val evidence = JSONArray()
        records.forEach { record ->
            evidence.put(JSONObject().apply {
                put("key", record.key)
                put("value", record.value ?: JSONObject.NULL)
                put("status", record.status)
                put("source", record.source)
                put("observed_at", "runtime; emulator or test environment")
                if (record.limitations.isNotEmpty()) put("limitations", JSONArray(record.limitations))
                record.applicableModel?.let { put("applicable_model", it) }
                record.applicableProfile?.let { put("applicable_profile", it) }
            })
        }
        return JSONObject().apply {
            put("schema_version", "1.0")
            put("synthetic", true)
            put("export_kind", "android_public_api")
            put("device", JSONObject().apply {
                put("model", "runtime-observation-not-PLF00WH")
                put("firmware_profile", "unknown")
            })
            put("evidence", evidence)
        }
    }
}

object JsonExporter {
    fun pretty(document: JSONObject): String = document.toString(2) + "\n"
}

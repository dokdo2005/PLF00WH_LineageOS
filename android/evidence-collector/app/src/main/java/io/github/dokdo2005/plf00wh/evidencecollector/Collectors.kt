package io.github.dokdo2005.plf00wh.evidencecollector

import android.app.ActivityManager
import android.content.Context
import android.content.pm.PackageManager
import android.opengl.GLES20
import android.os.Build
import android.os.Environment
import android.os.Process
import android.os.StatFs
import android.util.DisplayMetrics
import android.view.Display
import android.view.WindowManager
import java.util.Locale

private const val reportedLimitation = "Runtime observation; does not prove PLF00WH hardware or compatibility."

class DeviceInfoCollector {
    fun collect(): List<EvidenceRecord> = listOf(
        EvidenceRecord("android.build.model", Build.MODEL, limitations = listOf(reportedLimitation)),
        EvidenceRecord("android.build.device", Build.DEVICE, limitations = listOf(reportedLimitation)),
        EvidenceRecord("android.build.product", Build.PRODUCT, limitations = listOf(reportedLimitation)),
        EvidenceRecord("android.build.hardware", Build.HARDWARE, limitations = listOf(reportedLimitation)),
        EvidenceRecord("android.build.board", Build.BOARD, limitations = listOf(reportedLimitation)),
        EvidenceRecord("android.version.release", Build.VERSION.RELEASE),
        EvidenceRecord("android.version.sdk_int", Build.VERSION.SDK_INT),
        EvidenceRecord("android.version.security_patch", Build.VERSION.SECURITY_PATCH),
    )
}

class AbiCollector {
    fun collect(): List<EvidenceRecord> = listOf(
        EvidenceRecord("android.abi.supported", Build.SUPPORTED_ABIS.toList()),
        EvidenceRecord("android.abi.supported_32_bit", Build.SUPPORTED_32_BIT_ABIS.toList()),
        EvidenceRecord("android.abi.supported_64_bit", Build.SUPPORTED_64_BIT_ABIS.toList()),
        EvidenceRecord("android.process.is64_bit", Process.is64Bit(), limitations = listOf("Current app process only.")),
    )
}

class MemoryStorageCollector(private val context: Context) {
    fun collect(): List<EvidenceRecord> {
        val manager = context.getSystemService(Context.ACTIVITY_SERVICE) as ActivityManager
        val memory = ActivityManager.MemoryInfo().also(manager::getMemoryInfo)
        val stat = StatFs(Environment.getDataDirectory().path)
        return listOf(
            EvidenceRecord("android.memory.total_bytes", memory.totalMem),
            EvidenceRecord("android.memory.available_bytes", memory.availMem),
            EvidenceRecord("android.memory.low_ram_device", manager.isLowRamDevice),
            EvidenceRecord("android.storage.filesystem.total_bytes", stat.blockCountLong * stat.blockSizeLong, limitations = listOf("App-accessible filesystem only.")),
            EvidenceRecord("android.storage.filesystem.available_bytes", stat.availableBlocksLong * stat.blockSizeLong, limitations = listOf("App-accessible filesystem only.")),
        )
    }
}

class GraphicsCollector {
    // GL strings require a current EGL/GL context; the prototype reports Unknown until
    // the optional renderer screen creates one. No benchmark or stress work is done.
    fun collect(): List<EvidenceRecord> = listOf(
        EvidenceRecord("android.graphics.gl.vendor", null, "Unknown", limitations = listOf("Requires a current OpenGL ES context.")),
        EvidenceRecord("android.graphics.gl.renderer", null, "Unknown", limitations = listOf("Requires a current OpenGL ES context.")),
        EvidenceRecord("android.graphics.gl.version", null, "Unknown", limitations = listOf("Requires a current OpenGL ES context.")),
    )

    fun fromCurrentContext(): List<EvidenceRecord> = listOf(
        EvidenceRecord("android.graphics.gl.vendor", GLES20.glGetString(GLES20.GL_VENDOR), limitations = listOf(reportedLimitation)),
        EvidenceRecord("android.graphics.gl.renderer", GLES20.glGetString(GLES20.GL_RENDERER), limitations = listOf(reportedLimitation)),
        EvidenceRecord("android.graphics.gl.version", GLES20.glGetString(GLES20.GL_VERSION), limitations = listOf(reportedLimitation)),
    ).map { if (it.value == null) it.copy(value = null, status = "Unknown") else it }
}

class DisplayCollector(private val context: Context) {
    fun collect(): List<EvidenceRecord> {
        val manager = context.getSystemService(Context.WINDOW_SERVICE) as WindowManager
        val display = manager.defaultDisplay
        val metrics = DisplayMetrics().also(display::getMetrics)
        val modes = if (Build.VERSION.SDK_INT >= 23) display.supportedModes.map { "${it.physicalWidth}x${it.physicalHeight}@${String.format(Locale.US, "%.2f", it.refreshRate)}" } else emptyList()
        return listOf(
            EvidenceRecord("android.display.width_px", metrics.widthPixels),
            EvidenceRecord("android.display.height_px", metrics.heightPixels),
            EvidenceRecord("android.display.density_dpi", metrics.densityDpi),
            EvidenceRecord("android.display.refresh_rate_hz", display.refreshRate.toDouble()),
            EvidenceRecord("android.display.supported_modes", modes),
        )
    }
}

class FrameworkFeatureCollector(private val context: Context) {
    private val features = mapOf(
        "android.feature.opengles" to PackageManager.FEATURE_OPENGLES_EXTENSION_PACK,
        "android.feature.vulkan" to PackageManager.FEATURE_VULKAN_HARDWARE_LEVEL,
        "android.feature.touchscreen" to PackageManager.FEATURE_TOUCHSCREEN,
        "android.feature.multitouch" to PackageManager.FEATURE_TOUCHSCREEN_MULTITOUCH,
        "android.feature.wifi" to PackageManager.FEATURE_WIFI,
        "android.feature.bluetooth" to PackageManager.FEATURE_BLUETOOTH,
        "android.feature.bluetooth_le" to PackageManager.FEATURE_BLUETOOTH_LE,
        "android.feature.usb_host" to PackageManager.FEATURE_USB_HOST,
        "android.feature.usb_accessory" to PackageManager.FEATURE_USB_ACCESSORY,
        "android.feature.audio_output" to PackageManager.FEATURE_AUDIO_OUTPUT,
        "android.feature.accelerometer" to PackageManager.FEATURE_SENSOR_ACCELEROMETER,
        "android.feature.gyroscope" to PackageManager.FEATURE_SENSOR_GYROSCOPE,
        "android.feature.light_sensor" to PackageManager.FEATURE_SENSOR_LIGHT,
        "android.feature.proximity_sensor" to PackageManager.FEATURE_SENSOR_PROXIMITY,
    )

    fun collect(): List<EvidenceRecord> = features.map { (key, feature) ->
        EvidenceRecord(key, context.packageManager.hasSystemFeature(feature), limitations = listOf("Framework declaration only; not proof of working hardware or HAL."))
    }
}

class DeviceInfoCollectorBundle(private val context: Context) {
    fun collect(): List<EvidenceRecord> = buildList {
        addAll(DeviceInfoCollector().collect())
        addAll(AbiCollector().collect())
        addAll(MemoryStorageCollector(context).collect())
        addAll(GraphicsCollector().collect())
        addAll(DisplayCollector(context).collect())
        addAll(FrameworkFeatureCollector(context).collect())
    }
}

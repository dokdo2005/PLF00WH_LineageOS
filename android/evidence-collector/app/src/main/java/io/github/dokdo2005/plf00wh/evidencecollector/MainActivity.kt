package io.github.dokdo2005.plf00wh.evidencecollector

import android.app.Activity
import android.content.Intent
import android.os.Bundle
import android.view.Gravity
import android.view.ViewGroup
import android.widget.Button
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import android.widget.Toast
import java.nio.charset.StandardCharsets

class MainActivity : Activity() {
    private var records: List<EvidenceRecord> = emptyList()
    private var preview: TextView? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        title = "PLF00WH Evidence Collector"
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(32, 24, 32, 24)
        }
        root.addView(TextView(this).apply {
            text = "PLF00WH Evidence Collector\nPROTOTYPE / SYNTHETIC ONLY\nNo device profile is hard-coded."
            textSize = 20f
            gravity = Gravity.CENTER_HORIZONTAL
        })
        root.addView(TextView(this).apply {
            text = "Public API evidence only. This app never decides compatibility or installation readiness."
            setPadding(0, 20, 0, 20)
        })
        root.addView(button("Collect Evidence") { collectEvidence() })
        root.addView(button("Validate Evidence") { validateEvidence() })
        root.addView(button("Preview JSON") { preview?.text = currentJson() })
        root.addView(button("Export JSON") { requestExport() })
        preview = TextView(this).apply { setTextIsSelectable(true) }
        root.addView(ScrollView(this).apply {
            addView(preview)
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f)
        })
        setContentView(root)
    }

    private fun button(label: String, action: () -> Unit): Button = Button(this).apply {
        text = label
        setOnClickListener { action() }
    }

    private fun collectEvidence() {
        records = DeviceInfoCollectorBundle(this).collect()
        preview?.text = "Collected ${records.size} synthetic records. Tap Preview JSON."
    }

    private fun validateEvidence() {
        val errors = EvidenceValidator.validate(records)
        preview?.text = if (errors.isEmpty()) "Validation: PASS\nSynthetic export enforced." else "Validation: FAIL\n${errors.joinToString("\n")}"
    }

    private fun currentJson(): String = try {
        JsonExporter.pretty(EvidenceMapper.document(records))
    } catch (error: IllegalArgumentException) {
        "No valid evidence: ${error.message}"
    }

    private fun requestExport() {
        if (EvidenceValidator.validate(records).isNotEmpty()) {
            Toast.makeText(this, "Collect valid evidence first", Toast.LENGTH_SHORT).show()
            return
        }
        startActivityForResult(Intent(Intent.ACTION_CREATE_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "application/json"
            putExtra(Intent.EXTRA_TITLE, "plf00wh-evidence-synthetic.json")
        }, EXPORT_REQUEST)
    }

    @Deprecated("Activity result API is intentionally avoided to keep prototype dependencies minimal")
    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        if (requestCode == EXPORT_REQUEST && resultCode == RESULT_OK) {
            data?.data?.let { uri ->
                contentResolver.openOutputStream(uri)?.use { it.write(currentJson().toByteArray(StandardCharsets.UTF_8)) }
                Toast.makeText(this, "Synthetic JSON exported", Toast.LENGTH_SHORT).show()
            }
        }
    }

    companion object { private const val EXPORT_REQUEST = 1001 }
}

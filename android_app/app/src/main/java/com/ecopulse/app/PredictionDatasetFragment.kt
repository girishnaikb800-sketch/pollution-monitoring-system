package com.ecopulse.app

import android.content.Intent
import android.graphics.Color
import android.net.Uri
import android.os.Bundle
import android.os.Environment
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.FrameLayout
import android.widget.TextView
import android.widget.Toast
import androidx.core.content.FileProvider
import androidx.fragment.app.Fragment
import androidx.navigation.fragment.findNavController
import androidx.recyclerview.widget.LinearLayoutManager
import androidx.recyclerview.widget.RecyclerView
import org.json.JSONArray
import java.io.File
import java.io.FileOutputStream

/**
 * Excel-Style Spreadsheet Dataset Viewer.
 * Displays all 1,827 rows from the uploaded Bengaluru 5-Year dataset
 * with horizontal and vertical scrolling and Excel column headings.
 */
class PredictionDatasetFragment : Fragment() {

    private lateinit var rvDataset: RecyclerView
    private lateinit var tvSubtitle: TextView

    data class RowData(
        val date: String,
        val aqi: Int,
        val pm25: Double,
        val pm10: Double,
        val co2: Double,
        val no2: Double,
        val temp: Double,
        val hum: Double
    )

    private val rows = mutableListOf<RowData>()

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        return inflater.inflate(R.layout.fragment_prediction_dataset, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)

        // Back button
        view.findViewById<FrameLayout>(R.id.btn_back_dataset).setOnClickListener {
            findNavController().navigateUp()
        }

        tvSubtitle = view.findViewById(R.id.tv_dataset_subtitle)
        rvDataset = view.findViewById(R.id.rv_dataset_table)
        rvDataset.layoutManager = LinearLayoutManager(requireContext())

        // Export Excel button
        view.findViewById<FrameLayout>(R.id.btn_export_excel).setOnClickListener {
            exportExcelFile()
        }

        loadDatasetFromAssets()
    }

    private fun loadDatasetFromAssets() {
        try {
            val jsonStr = requireContext().assets.open("dataset_rows.json").bufferedReader().use { it.readText() }
            val jsonArray = JSONArray(jsonStr)
            rows.clear()
            for (i in 0 until jsonArray.length()) {
                val obj = jsonArray.getJSONObject(i)
                rows.add(
                    RowData(
                        date = obj.optString("d", ""),
                        aqi = obj.optInt("aqi", 0),
                        pm25 = obj.optDouble("pm25", 0.0),
                        pm10 = obj.optDouble("pm10", 0.0),
                        co2 = obj.optDouble("co2", 0.0),
                        no2 = obj.optDouble("no2", 0.0),
                        temp = obj.optDouble("temp", 0.0),
                        hum = obj.optDouble("hum", 0.0)
                    )
                )
            }
            tvSubtitle.text = "${rows.size} Historical Rows • 2020 to 2024"
            rvDataset.adapter = DatasetAdapter(rows)
        } catch (e: Exception) {
            e.printStackTrace()
            Toast.makeText(context, "Error loading dataset: ${e.message}", Toast.LENGTH_SHORT).show()
        }
    }

    private fun exportExcelFile() {
        try {
            val context = requireContext()
            val fileName = "bengaluru_pollution_5years.xlsx"
            val downloadsDir = Environment.getExternalStoragePublicDirectory(Environment.DIRECTORY_DOWNLOADS)
            val destFile = File(downloadsDir, fileName)

            context.assets.open(fileName).use { input ->
                FileOutputStream(destFile).use { output ->
                    input.copyTo(output)
                }
            }

            Toast.makeText(context, "Saved to Downloads: $fileName", Toast.LENGTH_LONG).show()

            try {
                val uri: Uri = FileProvider.getUriForFile(
                    context,
                    "${context.packageName}.fileprovider",
                    destFile
                )
                val intent = Intent(Intent.ACTION_VIEW).apply {
                    setDataAndType(uri, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
                    addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
                }
                startActivity(Intent.createChooser(intent, "Open in Excel / Sheets"))
            } catch (e: Exception) {
                // Ignore if viewer not installed
            }
        } catch (e: Exception) {
            Toast.makeText(context, "Export note: ${e.localizedMessage}", Toast.LENGTH_SHORT).show()
        }
    }

    inner class DatasetAdapter(private val list: List<RowData>) :
        RecyclerView.Adapter<DatasetAdapter.RowViewHolder>() {

        inner class RowViewHolder(v: View) : RecyclerView.ViewHolder(v) {
            val tvDate: TextView = v.findViewById(R.id.cell_date)
            val tvAqi: TextView = v.findViewById(R.id.cell_aqi)
            val tvPm25: TextView = v.findViewById(R.id.cell_pm25)
            val tvPm10: TextView = v.findViewById(R.id.cell_pm10)
            val tvCo2: TextView = v.findViewById(R.id.cell_co2)
            val tvNo2: TextView = v.findViewById(R.id.cell_no2)
            val tvTemp: TextView = v.findViewById(R.id.cell_temp)
            val tvHum: TextView = v.findViewById(R.id.cell_hum)
        }

        override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): RowViewHolder {
            val v = LayoutInflater.from(parent.context).inflate(R.layout.item_dataset_row, parent, false)
            return RowViewHolder(v)
        }

        override fun onBindViewHolder(holder: RowViewHolder, position: Int) {
            val item = list[position]

            // Alternate row background colors
            val bgColor = if (position % 2 == 0) Color.WHITE else Color.parseColor("#F8FAFC")
            holder.itemView.setBackgroundColor(bgColor)

            holder.tvDate.text = item.date
            holder.tvAqi.text = item.aqi.toString()
            holder.tvPm25.text = String.format("%.1f", item.pm25)
            holder.tvPm10.text = String.format("%.1f", item.pm10)
            holder.tvCo2.text = String.format("%.1f", item.co2)
            holder.tvNo2.text = String.format("%.1f", item.no2)
            holder.tvTemp.text = String.format("%.1f", item.temp)
            holder.tvHum.text = "${item.hum.toInt()}%"

            // AQI Color coding
            val aqiColor = when {
                item.aqi <= 50 -> Color.parseColor("#16A34A")
                item.aqi <= 100 -> Color.parseColor("#CA8A04")
                item.aqi <= 200 -> Color.parseColor("#EA580C")
                else -> Color.parseColor("#DC2626")
            }
            holder.tvAqi.setTextColor(aqiColor)
        }

        override fun getItemCount(): Int = list.size
    }
}

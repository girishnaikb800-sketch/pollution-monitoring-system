package com.ecopulse.app

import android.graphics.Color
import android.graphics.drawable.AnimationDrawable
import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.FrameLayout
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.TextView
import androidx.fragment.app.Fragment
import androidx.navigation.fragment.findNavController

/**
 * Screen 1: Master Prediction Interface.
 * Matches uploaded portrait master design media_1794083214586_181f7b8e.jpg.
 */
class PredictionFragment : Fragment() {

    private var selectedRangeDays = 4

    private lateinit var tab4Days: LinearLayout
    private lateinit var tab7Days: LinearLayout
    private lateinit var tabCustom: LinearLayout
    private lateinit var tv4Days: TextView
    private lateinit var tv7Days: TextView
    private lateinit var tvCustom: TextView

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        return inflater.inflate(R.layout.fragment_prediction, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)

        // 1. Back button -> Return to Dashboard
        view.findViewById<FrameLayout>(R.id.btn_back_prediction).setOnClickListener {
            findNavController().navigate(R.id.dashboardFragment)
        }

        // 1b. Start animated GIF on prediction hero banner
        view.findViewById<ImageView>(R.id.iv_prediction_banner_anim)?.post {
            (view.findViewById<ImageView>(R.id.iv_prediction_banner_anim)?.drawable as? AnimationDrawable)?.start()
        }

        // 2. Date Range selection tabs
        tab4Days = view.findViewById(R.id.tab_range_4days)
        tab7Days = view.findViewById(R.id.tab_range_7days)
        tabCustom = view.findViewById(R.id.tab_range_custom)
        tv4Days = view.findViewById(R.id.tv_tab_4days)
        tv7Days = view.findViewById(R.id.tv_tab_7days)
        tvCustom = view.findViewById(R.id.tv_tab_custom)

        fun updateTabs(days: Int) {
            selectedRangeDays = days
            if (days == 4) {
                tab4Days.setBackgroundResource(R.drawable.bg_pill_green)
                tv4Days.setTextColor(Color.WHITE)
                tab7Days.setBackgroundResource(R.drawable.bg_pill_outline)
                tv7Days.setTextColor(Color.parseColor("#0B2046"))
                tabCustom.setBackgroundResource(R.drawable.bg_pill_outline)
                tvCustom.setTextColor(Color.parseColor("#0B2046"))
            } else if (days == 7) {
                tab4Days.setBackgroundResource(R.drawable.bg_pill_outline)
                tv4Days.setTextColor(Color.parseColor("#0B2046"))
                tab7Days.setBackgroundResource(R.drawable.bg_pill_green)
                tv7Days.setTextColor(Color.WHITE)
                tabCustom.setBackgroundResource(R.drawable.bg_pill_outline)
                tvCustom.setTextColor(Color.parseColor("#0B2046"))
            } else {
                tab4Days.setBackgroundResource(R.drawable.bg_pill_outline)
                tv4Days.setTextColor(Color.parseColor("#0B2046"))
                tab7Days.setBackgroundResource(R.drawable.bg_pill_outline)
                tv7Days.setTextColor(Color.parseColor("#0B2046"))
                tabCustom.setBackgroundResource(R.drawable.bg_pill_green)
                tvCustom.setTextColor(Color.WHITE)
            }
        }

        tab4Days.setOnClickListener { updateTabs(4) }
        tab7Days.setOnClickListener { updateTabs(7) }
        tabCustom.setOnClickListener { updateTabs(14) }

        // 3. Open Dataset button -> Open Spreadsheet Viewer
        view.findViewById<View>(R.id.btn_open_dataset).setOnClickListener {
            findNavController().navigate(R.id.action_prediction_to_dataset)
        }

        // 4. View Prediction Results -> Open Second Interface
        view.findViewById<View>(R.id.btn_view_prediction_results).setOnClickListener {
            val bundle = Bundle().apply {
                putInt("forecast_days", selectedRangeDays)
            }
            findNavController().navigate(R.id.action_prediction_to_results, bundle)
        }
    }
}

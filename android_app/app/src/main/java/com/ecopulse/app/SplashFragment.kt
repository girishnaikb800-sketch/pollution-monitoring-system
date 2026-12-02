package com.ecopulse.app

import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.view.WindowInsets
import android.view.WindowInsetsController
import androidx.fragment.app.Fragment
import androidx.navigation.fragment.findNavController

/**
 * 3-second celebration splash screen shown ONLY after account creation / login,
 * displaying the AQI Monitor picture for 3 seconds before opening the Dashboard.
 */
class SplashFragment : Fragment() {

    private val handler = Handler(Looper.getMainLooper())
    private var hasNavigated = false

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        return inflater.inflate(R.layout.fragment_splash, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)

        // 1. Hide system bars for immersive edge-to-edge full-screen display
        hideSystemBars()

        // 2. Exactly 3.0-second delay after login/signup, then navigate to Dashboard
        handler.postDelayed({
            navigateToDashboard()
        }, 3000L)
    }

    override fun onResume() {
        super.onResume()
        hideSystemBars()
    }

    private fun navigateToDashboard() {
        if (!hasNavigated && isAdded) {
            hasNavigated = true
            showSystemBars()
            try {
                findNavController().navigate(R.id.action_splash_to_dashboard)
            } catch (e: Exception) {
                try {
                    findNavController().navigate(R.id.dashboardFragment)
                } catch (_: Exception) {}
            }
        }
    }

    private fun hideSystemBars() {
        activity?.window?.let { window ->
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                window.insetsController?.let { controller ->
                    controller.hide(WindowInsets.Type.statusBars() or WindowInsets.Type.navigationBars())
                    controller.systemBarsBehavior =
                        WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
                }
            } else {
                @Suppress("DEPRECATION")
                window.decorView.systemUiVisibility = (
                    View.SYSTEM_UI_FLAG_FULLSCREEN
                        or View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                        or View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                        or View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                        or View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
                        or View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                )
            }
        }
    }

    private fun showSystemBars() {
        activity?.window?.let { window ->
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                window.insetsController?.show(
                    WindowInsets.Type.statusBars() or WindowInsets.Type.navigationBars()
                )
            } else {
                @Suppress("DEPRECATION")
                window.decorView.systemUiVisibility = View.SYSTEM_UI_FLAG_VISIBLE
            }
        }
    }

    override fun onDestroyView() {
        super.onDestroyView()
        handler.removeCallbacksAndMessages(null)
        showSystemBars()
    }
}

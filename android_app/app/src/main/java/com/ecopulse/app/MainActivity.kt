package com.ecopulse.app

import android.content.pm.PackageManager
import android.os.Build
import android.os.Bundle
import android.view.View
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import androidx.navigation.NavController
import androidx.navigation.fragment.NavHostFragment
import androidx.navigation.ui.setupWithNavController
import com.google.android.material.bottomnavigation.BottomNavigationView

class MainActivity : AppCompatActivity() {

    private lateinit var navController: NavController
    private lateinit var bottomNav: BottomNavigationView

    private val permissionLauncher = registerForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { /* Permissions granted or handled in fragments */ }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setTheme(R.style.Theme_EcoPulse)
        setContentView(R.layout.activity_main)

        requestAppPermissions()

        val navHostFragment = supportFragmentManager
            .findFragmentById(R.id.nav_host_fragment) as NavHostFragment
        navController = navHostFragment.navController

        // Determine if user has already created an account / logged in
        val isLoggedIn = UserProfileDbHelper.getInstance(this).isRememberedSessionActive()

        // Configure start destination dynamically:
        // - Already logged in -> Open directly to User Dashboard (never ask for login again)
        // - Not logged in -> Open directly to Login/Sign Up (NO 3-second picture before login)
        val navGraph = navController.navInflater.inflate(R.navigation.nav_graph)
        navGraph.setStartDestination(if (isLoggedIn) R.id.dashboardFragment else R.id.loginFragment)
        navController.graph = navGraph

        bottomNav = findViewById(R.id.bottom_nav)

        // Connect bottom nav to nav controller
        bottomNav.setupWithNavController(navController)

        // Intercept item selection to navigate smoothly across the 5 tabs
        bottomNav.setOnItemSelectedListener { item ->
            val currentId = navController.currentDestination?.id
            if (currentId == item.itemId) {
                return@setOnItemSelectedListener false
            }
            try {
                when (item.itemId) {
                    R.id.dashboardFragment -> navController.navigate(R.id.dashboardFragment)
                    R.id.mapFragment -> navController.navigate(R.id.mapFragment)
                    R.id.predictionFragment -> navController.navigate(R.id.predictionFragment)
                    R.id.historyFragment -> navController.navigate(R.id.historyFragment)
                    R.id.profileFragment -> navController.navigate(R.id.profileFragment)
                }
            } catch (e: Exception) {
                // Ignore navigation state race conditions
            }
            true
        }

        // Listen for destination changes to show/hide bottom nav
        navController.addOnDestinationChangedListener { _, destination, _ ->
            when (destination.id) {
                R.id.loginFragment, R.id.splashFragment, R.id.editProfileFragment -> {
                    bottomNav.visibility = View.GONE
                }
                else -> {
                    bottomNav.visibility = View.VISIBLE
                }
            }
        }
    }

    private fun requestAppPermissions() {
        val permissions = mutableListOf(
            android.Manifest.permission.ACCESS_FINE_LOCATION,
            android.Manifest.permission.ACCESS_COARSE_LOCATION
        )
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            permissions.add(android.Manifest.permission.POST_NOTIFICATIONS)
        }
        val needed = permissions.filter {
            ContextCompat.checkSelfPermission(this, it) != PackageManager.PERMISSION_GRANTED
        }
        if (needed.isNotEmpty()) {
            permissionLauncher.launch(needed.toTypedArray())
        }
    }

    override fun onResume() {
        super.onResume()
        // Check connectivity immediately whenever user opens or switches back to the app
        NetworkAlertManager.checkAndAlertOnAppOpen(this)
        NetworkAlertManager.startMonitoring(this)
    }

    override fun onPause() {
        super.onPause()
        NetworkAlertManager.stopMonitoring(this)
    }

    override fun onDestroy() {
        super.onDestroy()
        NetworkAlertManager.stopMonitoring(this)
    }

    override fun onSupportNavigateUp(): Boolean {
        return navController.navigateUp() || super.onSupportNavigateUp()
    }
}

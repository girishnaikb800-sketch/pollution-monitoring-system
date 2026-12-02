package com.ecopulse.app

import android.graphics.Color
import android.os.Bundle
import android.text.InputType
import android.text.method.HideReturnsTransformationMethod
import android.text.method.PasswordTransformationMethod
import android.util.Patterns
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.CheckBox
import android.widget.EditText
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Toast
import androidx.core.view.WindowCompat
import androidx.fragment.app.Fragment
import androidx.navigation.fragment.findNavController
import com.google.android.material.dialog.MaterialAlertDialogBuilder

class LoginFragment : Fragment() {

    private var isLoginMode = true
    private var isPasswordVisible = false
    private var isConfirmPasswordVisible = false

    private lateinit var tvHeading: TextView
    private lateinit var tvSubtitle: TextView
    private lateinit var layoutFullName: LinearLayout
    private lateinit var etFullName: EditText
    private lateinit var etEmail: EditText
    private lateinit var etPassword: EditText
    private lateinit var etConfirmPassword: EditText
    private lateinit var layoutConfirmPassword: LinearLayout
    private lateinit var layoutRememberForgot: LinearLayout
    private lateinit var cbRememberMe: CheckBox
    private lateinit var tvForgotPassword: TextView
    private lateinit var btnLogin: LinearLayout
    private lateinit var tvLoginBtnText: TextView
    private lateinit var ivLoginBtnIcon: ImageView
    private lateinit var ivTogglePassword: ImageView
    private lateinit var ivToggleConfirmPassword: ImageView
    private lateinit var tvSwitchPrompt: TextView
    private lateinit var tvCreateAccount: TextView
    private lateinit var btnGoogle: LinearLayout

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        return inflater.inflate(R.layout.fragment_login, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        applySkyStatusBar()

        tvHeading = view.findViewById(R.id.tv_login_heading)
        tvSubtitle = view.findViewById(R.id.tv_login_subtitle)
        layoutFullName = view.findViewById(R.id.layout_signup_full_name)
        etFullName = view.findViewById(R.id.et_signup_full_name)
        etEmail = view.findViewById(R.id.et_email)
        etPassword = view.findViewById(R.id.et_password)
        etConfirmPassword = view.findViewById(R.id.et_confirm_password)
        layoutConfirmPassword = view.findViewById(R.id.layout_confirm_password)
        layoutRememberForgot = view.findViewById(R.id.layout_remember_forgot)
        cbRememberMe = view.findViewById(R.id.cb_remember_me)
        tvForgotPassword = view.findViewById(R.id.tv_forgot_password)
        btnLogin = view.findViewById(R.id.btn_login)
        tvLoginBtnText = view.findViewById(R.id.tv_login_btn_text)
        ivLoginBtnIcon = view.findViewById(R.id.iv_login_btn_icon)
        ivTogglePassword = view.findViewById(R.id.iv_toggle_password)
        ivToggleConfirmPassword = view.findViewById(R.id.iv_toggle_confirm_password)
        tvSwitchPrompt = view.findViewById(R.id.tv_auth_switch_prompt)
        tvCreateAccount = view.findViewById(R.id.tv_create_account)
        btnGoogle = view.findViewById(R.id.btn_google)

        val ctx = context
        if (ctx != null && UserProfileDbHelper.getInstance(ctx).isRememberedSessionActive()) {
            val nav = findNavController()
            if (nav.currentDestination?.id != R.id.dashboardFragment) {
                try {
                    nav.navigate(R.id.action_global_dashboard)
                } catch (_: Exception) {}
            }
            return
        }

        restoreRememberedIdentifier()
        setupListeners()
        switchToLogin()
    }

    override fun onResume() {
        super.onResume()
        applySkyStatusBar()
        val ctx = context
        if (ctx != null && UserProfileDbHelper.getInstance(ctx).isRememberedSessionActive()) {
            val nav = findNavController()
            if (nav.currentDestination?.id != R.id.dashboardFragment) {
                try {
                    nav.navigate(R.id.action_global_dashboard)
                } catch (_: Exception) {}
            }
        }
    }

    private fun applySkyStatusBar() {
        activity?.window?.let { win ->
            win.statusBarColor = Color.parseColor("#E6F3FE")
            WindowCompat.getInsetsController(win, win.decorView).isAppearanceLightStatusBars = true
        }
    }

    private fun restoreRememberedIdentifier() {
        val ctx = context ?: return
        val db = UserProfileDbHelper.getInstance(ctx)
        val remembered = db.getSavedRememberedIdentifier()
        if (remembered.isNotEmpty()) {
            etEmail.setText(remembered)
        }
        cbRememberMe.isChecked = true
    }

    private fun setupListeners() {
        btnLogin.setOnClickListener {
            if (isLoginMode) handleLogin() else handleSignup()
        }

        tvForgotPassword.setOnClickListener {
            showForgotPasswordStep1()
        }

        tvCreateAccount.setOnClickListener {
            if (isLoginMode) switchToSignup() else switchToLogin()
        }

        btnGoogle.setOnClickListener {
            showGoogleContinueDialog()
        }

        ivTogglePassword.setOnClickListener {
            isPasswordVisible = !isPasswordVisible
            applyPasswordVisibility(etPassword, ivTogglePassword, isPasswordVisible)
        }

        ivToggleConfirmPassword.setOnClickListener {
            isConfirmPasswordVisible = !isConfirmPasswordVisible
            applyPasswordVisibility(etConfirmPassword, ivToggleConfirmPassword, isConfirmPasswordVisible)
        }
    }

    private fun applyPasswordVisibility(editText: EditText, toggleIcon: ImageView, visible: Boolean) {
        val cursor = editText.selectionEnd.coerceAtLeast(0)
        if (visible) {
            editText.transformationMethod = HideReturnsTransformationMethod.getInstance()
            toggleIcon.setImageResource(R.drawable.ic_eye_open_navy)
        } else {
            editText.transformationMethod = PasswordTransformationMethod.getInstance()
            toggleIcon.setImageResource(R.drawable.ic_eye_off_navy)
        }
        editText.setSelection(minOf(cursor, editText.text?.length ?: 0))
    }

    private fun switchToLogin() {
        isLoginMode = true
        tvHeading.text = "Welcome Back!"
        tvSubtitle.text = "Login to continue."
        layoutFullName.visibility = View.GONE
        layoutConfirmPassword.visibility = View.GONE
        layoutRememberForgot.visibility = View.VISIBLE
        tvLoginBtnText.text = "Login"
        ivLoginBtnIcon.visibility = View.VISIBLE
        tvSwitchPrompt.text = "Don't have an account? "
        tvCreateAccount.text = "Sign Up  ›"
        etPassword.error = null
        etConfirmPassword.error = null
    }

    private fun switchToSignup() {
        isLoginMode = false
        tvHeading.text = "Create Account"
        tvSubtitle.text = "Sign up to get started."
        layoutFullName.visibility = View.VISIBLE
        layoutConfirmPassword.visibility = View.VISIBLE
        layoutRememberForgot.visibility = View.GONE
        tvLoginBtnText.text = "Sign Up"
        ivLoginBtnIcon.visibility = View.VISIBLE
        tvSwitchPrompt.text = "Already have an account? "
        tvCreateAccount.text = "Login  ›"
        etEmail.error = null
        etPassword.error = null
        etConfirmPassword.error = null
    }

    private fun isValidEmailOrPhone(input: String): Boolean {
        val trimmed = input.trim()
        if (trimmed.isEmpty()) return false
        if (Patterns.EMAIL_ADDRESS.matcher(trimmed).matches()) return true
        val compact = trimmed.replace(Regex("[\\s\\-()]"), "")
        return compact.matches(Regex("^\\+?[0-9]{10,13}$"))
    }

    private fun handleLogin() {
        val ctx = context ?: return
        val identifier = etEmail.text?.toString()?.trim().orEmpty()
        val password = etPassword.text?.toString().orEmpty()

        if (!isValidEmailOrPhone(identifier)) {
            etEmail.error = "Enter a valid email address or 10-digit mobile number"
            etEmail.requestFocus()
            return
        }

        if (password.length < 6) {
            etPassword.error = "Password must be at least 6 characters"
            etPassword.requestFocus()
            return
        }

        etEmail.error = null
        etPassword.error = null
        btnLogin.isEnabled = false
        tvLoginBtnText.text = "Checking..."

        val db = UserProfileDbHelper.getInstance(ctx)
        Thread {
            val result = db.authenticateUser(identifier, password)
            activity?.runOnUiThread {
                btnLogin.isEnabled = true
                tvLoginBtnText.text = "Login"

                result
                    .onSuccess { profile ->
                        db.markSessionActive(profile, identifier, rememberMe = cbRememberMe.isChecked)
                        Toast.makeText(ctx, "Welcome back, ${profile.fullName}!", Toast.LENGTH_SHORT).show()
                        findNavController().navigate(R.id.action_login_to_splash)
                    }
                    .onFailure { err ->
                        if (err is NoSuchElementException) {
                            // User does not exist (not registered in Neon Cloud or local database)
                            etEmail.error = "User does not exist. Please register first."
                            etEmail.requestFocus()
                            Toast.makeText(ctx, "User does not exist. Please register first.", Toast.LENGTH_LONG).show()

                            MaterialAlertDialogBuilder(ctx)
                                .setTitle("User Does Not Exist")
                                .setMessage("User does not exist for \"$identifier\". Please register your account first.")
                                .setPositiveButton("Register Now") { _, _ ->
                                    switchToSignup()
                                    etFullName.requestFocus()
                                }
                                .setNegativeButton("Cancel", null)
                                .show()
                        } else if (err is IllegalArgumentException) {
                            etPassword.error = "Incorrect password. Please try again."
                            etPassword.requestFocus()
                            Toast.makeText(ctx, "Incorrect password. Please try again.", Toast.LENGTH_SHORT).show()
                        } else {
                            etPassword.error = err.message ?: "Authentication failed"
                            etPassword.requestFocus()
                            Toast.makeText(ctx, err.message ?: "Authentication failed", Toast.LENGTH_SHORT).show()
                        }
                    }
            }
        }.start()
    }

    private fun handleSignup() {
        val ctx = context ?: return
        val fullName = etFullName.text?.toString()?.trim().orEmpty()
        val identifier = etEmail.text?.toString()?.trim().orEmpty()
        val password = etPassword.text?.toString().orEmpty()
        val confirmPassword = etConfirmPassword.text?.toString().orEmpty()

        if (fullName.length < 2) {
            etFullName.error = "Enter your full name (at least 2 characters)"
            etFullName.requestFocus()
            return
        }

        if (!isValidEmailOrPhone(identifier)) {
            etEmail.error = "Enter a valid email address or 10-digit mobile number"
            etEmail.requestFocus()
            return
        }

        if (password.length < 6) {
            etPassword.error = "Password must be at least 6 characters"
            etPassword.requestFocus()
            return
        }

        if (password != confirmPassword) {
            etConfirmPassword.error = "Passwords do not match"
            etConfirmPassword.requestFocus()
            return
        }

        etFullName.error = null
        etEmail.error = null
        etPassword.error = null
        etConfirmPassword.error = null
        btnLogin.isEnabled = false
        tvLoginBtnText.text = "Registering..."

        val db = UserProfileDbHelper.getInstance(ctx)
        Thread {
            val result = db.registerUser(fullName, identifier, password)
            activity?.runOnUiThread {
                btnLogin.isEnabled = true
                tvLoginBtnText.text = "Sign Up"

                result
                    .onSuccess { profile ->
                        db.markSessionActive(profile, identifier, rememberMe = true)
                        Toast.makeText(ctx, "Account created! Welcome, ${profile.fullName}", Toast.LENGTH_SHORT).show()
                        findNavController().navigate(R.id.action_login_to_splash)
                    }
                    .onFailure { err ->
                        MaterialAlertDialogBuilder(ctx)
                            .setTitle("Registration")
                            .setMessage(err.message ?: "Unable to create account.")
                            .setPositiveButton("Switch to Login") { _, _ -> switchToLogin() }
                            .setNegativeButton("OK", null)
                            .show()
                    }
            }
        }.start()
    }

    private fun showForgotPasswordStep1() {
        val ctx = context ?: return
        val container = LinearLayout(ctx).apply {
            orientation = LinearLayout.VERTICAL
            val pad = (20 * resources.displayMetrics.density).toInt()
            setPadding(pad, pad / 2, pad, 0)
        }

        val input = EditText(ctx).apply {
            hint = "Registered Phone Number / Email"
            setText(etEmail.text?.toString()?.trim().orEmpty())
            inputType = InputType.TYPE_TEXT_VARIATION_EMAIL_ADDRESS
            setSingleLine(true)
        }
        container.addView(input)

        MaterialAlertDialogBuilder(ctx)
            .setTitle("Forgot Password")
            .setMessage("Enter your registered phone number or email address to receive a password recovery code.")
            .setView(container)
            .setPositiveButton("Send Code") { _, _ ->
                val identifier = input.text?.toString()?.trim().orEmpty()
                if (!isValidEmailOrPhone(identifier)) {
                    Toast.makeText(ctx, "Please enter a valid email or mobile number", Toast.LENGTH_SHORT).show()
                    return@setPositiveButton
                }
                val db = UserProfileDbHelper.getInstance(ctx)
                Thread {
                    val exists = db.hasRegisteredAccount(identifier)
                    activity?.runOnUiThread {
                        if (!exists) {
                            Toast.makeText(ctx, "User does not exist for $identifier. Please register first.", Toast.LENGTH_LONG).show()
                            MaterialAlertDialogBuilder(ctx)
                                .setTitle("User Does Not Exist")
                                .setMessage("User does not exist for \"$identifier\". Please register your account first.")
                                .setPositiveButton("Register Now") { _, _ ->
                                    switchToSignup()
                                    etEmail.setText(identifier)
                                    etFullName.requestFocus()
                                }
                                .setNegativeButton("Cancel", null)
                                .show()
                            return@runOnUiThread
                        }
                        val otpCode = (100000..999999).random().toString()
                        showForgotPasswordStep2(identifier, otpCode)
                    }
                }.start()
            }
            .setNegativeButton("Cancel", null)
            .show()
    }

    private fun showForgotPasswordStep2(identifier: String, expectedCode: String) {
        val ctx = context ?: return
        val density = resources.displayMetrics.density
        val container = LinearLayout(ctx).apply {
            orientation = LinearLayout.VERTICAL
            val pad = (20 * density).toInt()
            setPadding(pad, pad / 2, pad, 0)
        }

        val etCode = EditText(ctx).apply {
            hint = "6-digit recovery code"
            inputType = InputType.TYPE_CLASS_NUMBER
            setSingleLine(true)
        }
        val etNewPassword = EditText(ctx).apply {
            hint = "New password (min 6 chars)"
            inputType = InputType.TYPE_CLASS_TEXT or InputType.TYPE_TEXT_VARIATION_PASSWORD
            setSingleLine(true)
        }
        val etConfirmNew = EditText(ctx).apply {
            hint = "Confirm new password"
            inputType = InputType.TYPE_CLASS_TEXT or InputType.TYPE_TEXT_VARIATION_PASSWORD
            setSingleLine(true)
        }

        container.addView(etCode)
        container.addView(etNewPassword)
        container.addView(etConfirmNew)

        MaterialAlertDialogBuilder(ctx)
            .setTitle("Reset Password")
            .setMessage("Account: $identifier\nVerification code: $expectedCode")
            .setView(container)
            .setPositiveButton("Update Password") { _, _ ->
                val enteredCode = etCode.text?.toString()?.trim().orEmpty()
                val newPass = etNewPassword.text?.toString().orEmpty()
                val confirmNew = etConfirmNew.text?.toString().orEmpty()

                if (enteredCode != expectedCode) {
                    Toast.makeText(ctx, "Incorrect verification code. Please try again.", Toast.LENGTH_SHORT).show()
                    return@setPositiveButton
                }
                if (newPass.length < 6) {
                    Toast.makeText(ctx, "New password must be at least 6 characters", Toast.LENGTH_SHORT).show()
                    return@setPositiveButton
                }
                if (newPass != confirmNew) {
                    Toast.makeText(ctx, "Passwords do not match", Toast.LENGTH_SHORT).show()
                    return@setPositiveButton
                }

                UserProfileDbHelper.getInstance(ctx).resetPassword(identifier, newPass)
                    .onSuccess {
                        etEmail.setText(identifier)
                        etPassword.setText("")
                        Toast.makeText(ctx, "Password updated! Please log in.", Toast.LENGTH_LONG).show()
                    }
                    .onFailure { err ->
                        Toast.makeText(ctx, err.message ?: "Password reset failed", Toast.LENGTH_SHORT).show()
                    }
            }
            .setNegativeButton("Cancel", null)
            .show()
    }

    private fun showGoogleContinueDialog() {
        val ctx = context ?: return
        val db = UserProfileDbHelper.getInstance(ctx)
        val savedEmails = db.getSavedEmailAccounts()

        if (savedEmails.isNotEmpty()) {
            val labels = savedEmails.map { "${it.second} (${it.first})" } + "Use another Google account"
            MaterialAlertDialogBuilder(ctx)
                .setTitle("Choose a Google Account")
                .setItems(labels.toTypedArray()) { _, which ->
                    if (which == labels.lastIndex) {
                        promptGoogleEmailInput()
                    } else {
                        val (email, name) = savedEmails[which]
                        completeGoogleSignIn(email, name)
                    }
                }
                .setNegativeButton("Cancel", null)
                .show()
        } else {
            promptGoogleEmailInput()
        }
    }

    private fun promptGoogleEmailInput() {
        val ctx = context ?: return
        val container = LinearLayout(ctx).apply {
            orientation = LinearLayout.VERTICAL
            val pad = (20 * resources.displayMetrics.density).toInt()
            setPadding(pad, pad / 2, pad, 0)
        }
        val etGoogleEmail = EditText(ctx).apply {
            hint = "yourname@gmail.com"
            inputType = InputType.TYPE_TEXT_VARIATION_EMAIL_ADDRESS
            setSingleLine(true)
            val prefill = etEmail.text?.toString()?.trim().orEmpty()
            if (prefill.contains("@")) setText(prefill)
        }
        container.addView(etGoogleEmail)

        MaterialAlertDialogBuilder(ctx)
            .setTitle("Continue with Google")
            .setMessage("Enter your Google email address to sign in to AQI Monitor:")
            .setView(container)
            .setPositiveButton("Continue") { _, _ ->
                val email = etGoogleEmail.text?.toString()?.trim().orEmpty()
                if (!Patterns.EMAIL_ADDRESS.matcher(email).matches()) {
                    Toast.makeText(ctx, "Please enter a valid Google email address", Toast.LENGTH_SHORT).show()
                    return@setPositiveButton
                }
                completeGoogleSignIn(email, null)
            }
            .setNegativeButton("Cancel", null)
            .show()
    }

    private fun completeGoogleSignIn(email: String, displayName: String?) {
        val ctx = context ?: return
        val db = UserProfileDbHelper.getInstance(ctx)
        Thread {
            val result = db.signInWithGoogleAccount(email, displayName)
            activity?.runOnUiThread {
                result
                    .onSuccess { profile ->
                        db.markSessionActive(profile, email, rememberMe = true)
                        Toast.makeText(ctx, "Signed in as ${profile.fullName}", Toast.LENGTH_SHORT).show()
                        findNavController().navigate(R.id.action_login_to_splash)
                    }
                    .onFailure { err ->
                        if (err is NoSuchElementException) {
                            Toast.makeText(ctx, "User does not exist. Please register first.", Toast.LENGTH_LONG).show()
                            MaterialAlertDialogBuilder(ctx)
                                .setTitle("User Does Not Exist")
                                .setMessage("User does not exist for \"$email\". Please register your account first.")
                                .setPositiveButton("Register Now") { _, _ ->
                                    switchToSignup()
                                    etEmail.setText(email)
                                    etFullName.requestFocus()
                                }
                                .setNegativeButton("Cancel", null)
                                .show()
                        } else {
                            Toast.makeText(ctx, err.message ?: "Google Sign-In failed", Toast.LENGTH_SHORT).show()
                        }
                    }
            }
        }.start()
    }
}

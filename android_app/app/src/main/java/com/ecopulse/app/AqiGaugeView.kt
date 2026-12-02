package com.ecopulse.app

import android.animation.ValueAnimator
import android.content.Context
import android.graphics.*
import android.util.AttributeSet
import android.view.View
import android.view.animation.DecelerateInterpolator
import kotlin.math.cos
import kotlin.math.min
import kotlin.math.sin

/**
 * Authentic Large Vehicle Dashboard Speedometer AQI Gauge Cluster.
 *
 * Sized to fill the white card boldly and prominently (occupying ~82% of the card):
 * - Large 180-degree semicircular multicolour speedometer arc
 * - 6 distinct zones: Green (0-50), Lime (51-100), Yellow (101-200), Orange (201-300),
 *   Red (301-400), Dark Red (401-500)
 * - Clear category labels curved gracefully outside the arc
 * - Prominent numerical scale markings (0, 50, 100, 200, 300, 400, 500)
 * - 3D dual-tone red vehicle needle with specular center spine and drop shadow
 * - Metallic circular center pivot (chrome hub cap)
 * - Large bold AQI value and dynamic status pill badge
 * - Zero clipping or boundary crossing
 */
class AqiGaugeView @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : View(context, attrs, defStyleAttr) {

    private var displayedAqi: Float = 50f
    private var targetAqi: Float = 50f
    private var animator: ValueAnimator? = null

    // 6-segment speedometer colors
    private val segmentColors = intArrayOf(
        Color.parseColor("#16A34A"), // Green        (0 - 50)
        Color.parseColor("#84CC16"), // Light Green  (51 - 100)
        Color.parseColor("#EAB308"), // Yellow       (101 - 200)
        Color.parseColor("#F97316"), // Orange       (201 - 300)
        Color.parseColor("#EF4444"), // Red          (301 - 400)
        Color.parseColor("#991B1B")  // Dark Red     (401 - 500)
    )

    private val categoryLabels = arrayOf("Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe")
    private val scaleNumbers = arrayOf("0", "50", "100", "200", "300", "400", "500")

    // Paints
    private val cardPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = Color.WHITE
    }

    private val cardBorderPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 3f
        color = Color.parseColor("#C8E5F9")
    }

    private val arcPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
    }

    private val dividerPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 3.5f
        color = Color.WHITE
    }

    private val blueLinePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 2.2f
        color = Color.parseColor("#60A5FA")
    }

    private val majorTickPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 2.4f
        color = Color.parseColor("#64748B")
    }

    private val minorTickPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.3f
        color = Color.parseColor("#CBD5E1")
    }

    private val outerLabelPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        textAlign = Paint.Align.CENTER
        color = Color.parseColor("#0B2046")
        isFakeBoldText = true
    }

    private val scaleNumPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        textAlign = Paint.Align.CENTER
        color = Color.parseColor("#0B2046")
        isFakeBoldText = true
    }

    private val aqiHeaderPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        textAlign = Paint.Align.CENTER
        color = Color.parseColor("#0B2046")
        isFakeBoldText = true
        letterSpacing = 0.08f
    }

    private val numberPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        textAlign = Paint.Align.CENTER
        color = Color.parseColor("#0B2046")
        isFakeBoldText = true
    }

    private val badgeBgPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
    }

    private val badgeStrokePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.8f
    }

    private val badgeTextPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        textAlign = Paint.Align.CENTER
        isFakeBoldText = true
    }

    // Needle Paints
    private val needleTopPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
    }

    private val needleBottomPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
    }

    private val needleSpinePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 1.6f
        color = Color.parseColor("#FEE2E2")
    }

    private val needleShadowPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = Color.parseColor("#26000000")
    }

    private val needleTopPath = Path()
    private val needleBottomPath = Path()
    private val needleShadowPath = Path()

    private val cardRect = RectF()
    private val arcRect = RectF()
    private val badgeRect = RectF()

    fun setAqi(aqi: Int) {
        val target = aqi.toFloat().coerceIn(0f, 500f)
        if (target == targetAqi && animator?.isRunning == true) return
        targetAqi = target
        animator?.cancel()
        val startVal = displayedAqi
        animator = ValueAnimator.ofFloat(startVal, target).apply {
            duration = 900
            interpolator = DecelerateInterpolator(1.6f)
            addUpdateListener { anim ->
                displayedAqi = anim.animatedValue as Float
                invalidate()
            }
            start()
        }
    }

    fun getAqi(): Int = targetAqi.toInt()

    private fun aqiToAngle(aqi: Float): Float {
        val v = aqi.coerceIn(0f, 500f)
        return when {
            v <= 50f  -> 180f + (v / 50f) * 30f
            v <= 100f -> 210f + ((v - 50f) / 50f) * 30f
            v <= 200f -> 240f + ((v - 100f) / 100f) * 30f
            v <= 300f -> 270f + ((v - 200f) / 100f) * 30f
            v <= 400f -> 300f + ((v - 300f) / 100f) * 30f
            else      -> 330f + ((v - 400f) / 100f) * 30f
        }
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)

        val w = width.toFloat()
        val h = height.toFloat()
        if (w <= 0 || h <= 0) return

        // ══════════════════════════════════════════════════════════
        // LAYER 1: WHITE ROUNDED RECTANGULAR CARD
        // ══════════════════════════════════════════════════════════
        val cardPad = 8f
        cardRect.set(cardPad, cardPad, w - cardPad, h - cardPad)
        canvas.drawRoundRect(cardRect, 38f, 38f, cardPaint)
        canvas.drawRoundRect(cardRect, 38f, 38f, cardBorderPaint)

        // ══════════════════════════════════════════════════════════
        // LARGE, PROMINENT SPEEDOMETER DIMENSIONS (MATCHING MASTER)
        // ══════════════════════════════════════════════════════════
        val cx = w / 2f

        // Large outer radius occupying ~82% of card width
        val outerRadius = min(w * 0.405f, h * 0.54f)
        val bandThickness = outerRadius * 0.205f
        val arcRadius = outerRadius - bandThickness / 2f
        val innerRadius = outerRadius - bandThickness
        val labelRadius = outerRadius + outerRadius * 0.08f
        val capRadius = outerRadius * 0.115f
        val badgeH = outerRadius * 0.18f

        // Anchor cy near 72% of card height for large semicircular presence
        val cy = h * 0.72f

        // ══════════════════════════════════════════════════════════
        // LAYER 2: 6-ZONE MULTICOLOUR SPEEDOMETER ARC
        // ══════════════════════════════════════════════════════════
        arcPaint.strokeWidth = bandThickness
        arcRect.set(cx - arcRadius, cy - arcRadius, cx + arcRadius, cy + arcRadius)

        for (i in 0..5) {
            arcPaint.color = segmentColors[i]
            val startAngle = 180f + i * 30f
            canvas.drawArc(arcRect, startAngle, 30f, false, arcPaint)
        }

        // White radial dividers between segments
        for (i in 1..5) {
            val angleDeg = 180f + i * 30f
            val rad = Math.toRadians(angleDeg.toDouble())
            val x1 = cx + ((innerRadius - 2f) * cos(rad)).toFloat()
            val y1 = cy + ((innerRadius - 2f) * sin(rad)).toFloat()
            val x2 = cx + ((outerRadius + 2f) * cos(rad)).toFloat()
            val y2 = cy + ((outerRadius + 2f) * sin(rad)).toFloat()
            canvas.drawLine(x1, y1, x2, y2, dividerPaint)
        }

        // ══════════════════════════════════════════════════════════
        // LAYER 3: THIN BLUE INNER ARC & SCALE TICKS
        // ══════════════════════════════════════════════════════════
        val blueArcRect = RectF(cx - innerRadius, cy - innerRadius, cx + innerRadius, cy + innerRadius)
        canvas.drawArc(blueArcRect, 180f, 180f, false, blueLinePaint)

        // Major scale ticks (0, 50, 100, 200, 300, 400, 500)
        val majorTickLen = outerRadius * 0.045f
        for (i in 0..6) {
            val angleDeg = 180f + i * 30f
            val rad = Math.toRadians(angleDeg.toDouble())
            val x1 = cx + (innerRadius * cos(rad)).toFloat()
            val y1 = cy + (innerRadius * sin(rad)).toFloat()
            val x2 = cx + ((innerRadius - majorTickLen) * cos(rad)).toFloat()
            val y2 = cy + ((innerRadius - majorTickLen) * sin(rad)).toFloat()
            canvas.drawLine(x1, y1, x2, y2, majorTickPaint)
        }

        // Minor ticks
        val minorTickLen = outerRadius * 0.024f
        for (i in 0..24) {
            if (i % 4 == 0) continue
            val angleDeg = 180f + (i * 180f / 24f)
            val rad = Math.toRadians(angleDeg.toDouble())
            val x1 = cx + (innerRadius * cos(rad)).toFloat()
            val y1 = cy + (innerRadius * sin(rad)).toFloat()
            val x2 = cx + ((innerRadius - minorTickLen) * cos(rad)).toFloat()
            val y2 = cy + ((innerRadius - minorTickLen) * sin(rad)).toFloat()
            canvas.drawLine(x1, y1, x2, y2, minorTickPaint)
        }

        // ══════════════════════════════════════════════════════════
        // LAYER 4: SCALE NUMBERS (0, 50, 100, 200, 300, 400, 500)
        // ══════════════════════════════════════════════════════════
        scaleNumPaint.textSize = outerRadius * 0.105f
        val numRadius = innerRadius - outerRadius * 0.09f
        for (i in 0..6) {
            val angleDeg = 180f + i * 30f
            val rad = Math.toRadians(angleDeg.toDouble())
            val nx = cx + (numRadius * cos(rad)).toFloat()
            val ny = cy + (numRadius * sin(rad)).toFloat() + scaleNumPaint.textSize * 0.35f
            canvas.drawText(scaleNumbers[i], nx, ny, scaleNumPaint)
        }

        // ══════════════════════════════════════════════════════════
        // LAYER 5: CURVED OUTER CATEGORY LABELS
        // ══════════════════════════════════════════════════════════
        outerLabelPaint.textSize = outerRadius * 0.095f
        for (i in 0..5) {
            val midAngleDeg = 180f + i * 30f + 15f
            val rad = Math.toRadians(midAngleDeg.toDouble())
            val lx = cx + (labelRadius * cos(rad)).toFloat()
            val ly = cy + (labelRadius * sin(rad)).toFloat()

            canvas.save()
            // Rotate label tangentially along arc curve
            val rotAngle = midAngleDeg + 90f
            canvas.rotate(rotAngle, lx, ly)
            canvas.drawText(categoryLabels[i], lx, ly, outerLabelPaint)
            canvas.restore()
        }

        // ══════════════════════════════════════════════════════════
        // LAYER 6: 3D VEHICLE SPEEDOMETER NEEDLE
        // ══════════════════════════════════════════════════════════
        val needleAngle = aqiToAngle(displayedAqi)
        val needleLength = innerRadius * 0.94f
        val needleBaseWidth = outerRadius * 0.065f
        val tailLength = outerRadius * 0.11f

        canvas.save()
        canvas.rotate(needleAngle, cx, cy)

        // Drop shadow
        needleShadowPath.reset()
        needleShadowPath.moveTo(needleLength + 4f, 3f)
        needleShadowPath.lineTo(0f, -needleBaseWidth + 3f)
        needleShadowPath.lineTo(-tailLength + 4f, 3f)
        needleShadowPath.lineTo(0f, needleBaseWidth + 3f)
        needleShadowPath.close()
        canvas.save()
        canvas.translate(cx, cy)
        canvas.drawPath(needleShadowPath, needleShadowPaint)

        // Upper Facet (Illuminated Red)
        needleTopPath.reset()
        needleTopPath.moveTo(needleLength, 0f)
        needleTopPath.lineTo(0f, -needleBaseWidth)
        needleTopPath.lineTo(-tailLength, -needleBaseWidth * 0.35f)
        needleTopPath.lineTo(-tailLength - 3f, 0f)
        needleTopPath.lineTo(0f, 0f)
        needleTopPath.close()

        needleTopPaint.shader = LinearGradient(
            0f, -needleBaseWidth, needleLength, 0f,
            Color.parseColor("#FF4D4D"), Color.parseColor("#DC2626"),
            Shader.TileMode.CLAMP
        )
        canvas.drawPath(needleTopPath, needleTopPaint)

        // Lower Facet (Maroon Shadow)
        needleBottomPath.reset()
        needleBottomPath.moveTo(needleLength, 0f)
        needleBottomPath.lineTo(0f, 0f)
        needleBottomPath.lineTo(-tailLength - 3f, 0f)
        needleBottomPath.lineTo(-tailLength, needleBaseWidth * 0.35f)
        needleBottomPath.lineTo(0f, needleBaseWidth)
        needleBottomPath.close()

        needleBottomPaint.shader = LinearGradient(
            0f, 0f, 0f, needleBaseWidth,
            Color.parseColor("#B91C1C"), Color.parseColor("#7F1D1D"),
            Shader.TileMode.CLAMP
        )
        canvas.drawPath(needleBottomPath, needleBottomPaint)

        // Specular spine highlight
        canvas.drawLine(0f, 0f, needleLength * 0.92f, 0f, needleSpinePaint)
        canvas.restore() // restore translate
        canvas.restore() // restore rotate

        // ══════════════════════════════════════════════════════════
        // LAYER 7: METALLIC CIRCULAR NEEDLE PIVOT (CHROME HUB CAP)
        // ══════════════════════════════════════════════════════════
        val darkRimPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            color = Color.parseColor("#0F172A")
        }
        canvas.drawCircle(cx, cy, capRadius + 2f, darkRimPaint)

        // Chrome gradient ring
        val chromeGradient = RadialGradient(
            cx - capRadius * 0.25f, cy - capRadius * 0.25f, capRadius,
            intArrayOf(
                Color.parseColor("#FFFFFF"),
                Color.parseColor("#CBD5E1"),
                Color.parseColor("#64748B"),
                Color.parseColor("#334155")
            ),
            floatArrayOf(0f, 0.45f, 0.85f, 1f),
            Shader.TileMode.CLAMP
        )
        val chromePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            shader = chromeGradient
        }
        canvas.drawCircle(cx, cy, capRadius, chromePaint)

        // Inner convex metallic disc
        val innerCapRadius = capRadius * 0.70f
        val innerCapGradient = RadialGradient(
            cx - innerCapRadius * 0.2f, cy - innerCapRadius * 0.2f, innerCapRadius,
            intArrayOf(Color.parseColor("#F1F5F9"), Color.parseColor("#94A3B8")),
            floatArrayOf(0f, 1f),
            Shader.TileMode.CLAMP
        )
        val innerCapPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            shader = innerCapGradient
        }
        canvas.drawCircle(cx, cy, innerCapRadius, innerCapPaint)

        // Center dark axle pin
        val pinRadius = capRadius * 0.26f
        val pinPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            color = Color.parseColor("#1E293B")
        }
        canvas.drawCircle(cx, cy, pinRadius, pinPaint)

        // Specular glint
        val glintPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.FILL
            color = Color.WHITE
        }
        canvas.drawCircle(cx - pinRadius * 0.35f, cy - pinRadius * 0.35f, pinRadius * 0.35f, glintPaint)

        // ══════════════════════════════════════════════════════════
        // LAYER 8: CENTRAL TYPOGRAPHY (AQI + NUMBER)
        // ══════════════════════════════════════════════════════════
        aqiHeaderPaint.textSize = outerRadius * 0.13f
        val headerY = cy - outerRadius * 0.46f
        canvas.drawText("AQI", cx, headerY, aqiHeaderPaint)

        // Huge, bold numerical value
        numberPaint.textSize = outerRadius * 0.42f
        val aqiText = displayedAqi.toInt().toString()
        val numY = cy - capRadius - 8f
        canvas.drawText(aqiText, cx, numY, numberPaint)

        // ══════════════════════════════════════════════════════════
        // LAYER 9: DYNAMIC STATUS PILL BADGE
        // ══════════════════════════════════════════════════════════
        val (statusText, statusBgColor, statusTextColor, statusBorderColor) = getStatusBadge(displayedAqi.toInt())
        badgeBgPaint.color = statusBgColor
        badgeStrokePaint.color = statusBorderColor
        badgeTextPaint.color = statusTextColor
        badgeTextPaint.textSize = outerRadius * 0.12f

        val badgeW = outerRadius * 0.70f
        val badgeY = cy + capRadius + 12f
        badgeRect.set(cx - badgeW / 2f, badgeY, cx + badgeW / 2f, badgeY + badgeH)

        canvas.drawRoundRect(badgeRect, badgeH / 2f, badgeH / 2f, badgeBgPaint)
        canvas.drawRoundRect(badgeRect, badgeH / 2f, badgeH / 2f, badgeStrokePaint)
        canvas.drawText(statusText, cx, badgeY + badgeH * 0.68f, badgeTextPaint)
    }

    private fun getStatusBadge(aqi: Int): StatusBadgeInfo = when {
        aqi <= 50  -> StatusBadgeInfo("🍃 Good", Color.parseColor("#DCFCE7"), Color.parseColor("#15803D"), Color.parseColor("#86EFAC"))
        aqi <= 100 -> StatusBadgeInfo("🌱 Satisfactory", Color.parseColor("#ECFCCB"), Color.parseColor("#4D7C0F"), Color.parseColor("#BEF264"))
        aqi <= 200 -> StatusBadgeInfo("🌤 Moderate", Color.parseColor("#FEF9C3"), Color.parseColor("#A16207"), Color.parseColor("#FDE047"))
        aqi <= 300 -> StatusBadgeInfo("😷 Poor", Color.parseColor("#FFEDD5"), Color.parseColor("#C2410C"), Color.parseColor("#FDBA74"))
        aqi <= 400 -> StatusBadgeInfo("⚠️ Very Poor", Color.parseColor("#FEE2E2"), Color.parseColor("#B91C1C"), Color.parseColor("#FCA5A5"))
        else       -> StatusBadgeInfo("☠️ Severe", Color.parseColor("#F3E8FF"), Color.parseColor("#6B21A8"), Color.parseColor("#D8B4FE"))
    }

    data class StatusBadgeInfo(
        val text: String,
        val bgColor: Int,
        val textColor: Int,
        val borderColor: Int
    )

    override fun onMeasure(widthMeasureSpec: Int, heightMeasureSpec: Int) {
        val w = MeasureSpec.getSize(widthMeasureSpec)
        // 1.56 aspect ratio provides ample vertical height for large speedometer
        val desiredH = (w / 1.56f).toInt()
        setMeasuredDimension(w, desiredH)
    }

    override fun onDetachedFromWindow() {
        super.onDetachedFromWindow()
        animator?.cancel()
    }
}

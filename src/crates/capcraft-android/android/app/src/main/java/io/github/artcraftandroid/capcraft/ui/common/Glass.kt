package io.github.artcraftandroid.capcraft.ui.common

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

/**
 * Liquid-glass look: tinted fill, specular rim and soft lift. No backdrop blur.
 * Keep [elevation] at 0 when [alpha] is below 1, or the shadow shows through.
 */
fun Modifier.glass(
    shape: Shape,
    tint: Color = Color.White,
    alpha: Float = 1f,
    elevation: Dp = 0.dp,
): Modifier = this
    .shadow(elevation, shape, clip = false, ambient = Color(0x55000000), spot = Color(0x55000000))
    .clip(shape)
    .background(tint.copy(alpha = alpha))
    .background(Brush.verticalGradient(listOf(Color(0x99FFFFFF), Color(0x00FFFFFF), Color(0x40FFFFFF))))
    .border(1.dp, Brush.linearGradient(listOf(Color.White, Color(0x1A1C3A24), Color.White)), shape)

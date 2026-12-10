package jp.denki2

import android.content.Context
import androidx.core.content.edit

/** App-wide disclosure preference, kept separate from learning records. */
class ZhSettings(context: Context) {
    private val preferences=context.applicationContext.getSharedPreferences("display_settings",Context.MODE_PRIVATE)
    var expanded: Boolean
        get()=preferences.getBoolean("zhExpanded",false)
        set(value) { preferences.edit { putBoolean("zhExpanded",value) } }

    /** 現在選択中の訳文言語。"" = 原文のみ、"zh" / "vi" / "hi" */
    var lang: String
        get()=preferences.getString("lang","") ?: ""
        set(value) { preferences.edit { putString("lang",value) } }
}

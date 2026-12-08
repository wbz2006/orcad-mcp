set rc [catch { Open [file join $::env(ORCAD_EXP4_DIR) exp4.opj] } e]
return "open rc=$rc e=$e"

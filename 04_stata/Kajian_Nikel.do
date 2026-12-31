* Value Added Nikel untuk Siapa?
* Azka Azfalah Nauval
* Data: folder 02_data_olah | Cara pakai: tekan Run (Ctrl+D) tanpa memblok baris
clear all
set more off
capture log close _all

cd "C:\path\to\nickel-value-added-2026"      // ganti dengan lokasi folder ini
global data "02_data_olah"
global log "04_stata/log"
global output "05_hasil/stata"

* Berhenti di sini kalau datanya belum dipindahkan
confirm file "$data/data_nikel.csv"
capture mkdir "$output"
capture mkdir "$output/Kajian_Nikel"

log using "$log/Kajian_Nikel.log", replace text

* Pembanding otomatis: hasil Stata dicek dengan hasil Python
capture program drop cek
program define cek
    args nama hasil target tol
    if abs((`hasil') - (`target')) <= `tol' {
        display as result "COCOK | `nama' | Stata = " %9.3f (`hasil') " | Python = " %9.3f (`target')
    }
    else {
        display as error  "BEDA  | `nama' | Stata = " %9.3f (`hasil') " | Python = " %9.3f (`target')
    }
end

* Cek satu kabupaten: ceknilai variabel "kabupaten" angka_python
capture program drop ceknilai
program define ceknilai
    args v kab target
    quietly summarize `v' if kabupaten == "`kab'", meanonly
    cek "`v', `kab'" `=r(mean)' `target' 0.01
end

label drop _all
global o "$output/Kajian_Nikel"

***********************************************************************
* 1. MENYIAPKAN DATA
***********************************************************************
* 1a. PDRB, belanja warga, penduduk, pendapatan daerah (7 kabupaten, 2019-2025)
import delimited "$data/data_nikel.csv", clear varnames(1) asdouble
label define kel 0 "Pembanding" 1 "Smelter", replace
label values smelter kel
label variable pdrb_adhb         "PDRB harga berlaku (Rp miliar)"
label variable pdrb_adhk         "PDRB harga konstan 2010 (Rp miliar)"
label variable krt_adhb          "Belanja rumah tangga harga berlaku (Rp miliar)"
label variable krt_adhk          "Belanja rumah tangga harga konstan 2010 (Rp miliar)"
label variable penduduk_ribu     "Penduduk (ribu jiwa)"
label variable pendapatan_daerah "Pendapatan daerah (Rp miliar)"
describe
summarize pdrb_adhb pdrb_adhk krt_adhb krt_adhk penduduk_ribu pendapatan_daerah
isid kabupaten tahun
gen double porsi_krt   = 100*krt_adhb/pdrb_adhb
gen double belanja_org = krt_adhk/penduduk_ribu
label variable porsi_krt   "Belanja rumah tangga, persen PDRB"
label variable belanja_org "Belanja riil per orang (Rp juta, harga 2010)"
format porsi_krt %5.1f
encode kabupaten, gen(kab)
tabulate kab tahun, summarize(porsi_krt) means
save "$o/panel_nikel.dta", replace

* 1b. Komponen PDRB
import delimited "$data/komponen_nikel.csv", clear varnames(1) asdouble
label define kel 0 "Pembanding" 1 "Smelter", replace
label values smelter kel
save "$o/komponen.dta", replace

* 1c. Pengeluaran per kapita dari survei BPS
import delimited "$data/ipm_pengeluaran_nikel.csv", clear varnames(1) asdouble
label define kel 0 "Pembanding" 1 "Smelter", replace
label values smelter kel
save "$o/survei.dta", replace

* 1d. Kas daerah dan dana bagi hasil minerba (DJPK)
import delimited "$data/kas_daerah.csv", clear varnames(1) asdouble
label define kel 0 "Pembanding" 1 "Smelter", replace
label values smelter kel
save "$o/kas_daerah.dta", replace
import delimited "$data/dbh_minerba.csv", clear varnames(1) asdouble
label define kel 0 "Pembanding" 1 "Smelter", replace
label values smelter kel
save "$o/dbh_minerba.dta", replace

* 1e. Pneumonia balita (Dinkes Sulawesi Tengah)
import delimited "$data/pneumonia_2019_2025.csv", clear varnames(1) asdouble
label define kel 0 "Pembanding" 1 "Smelter", replace
label values smelter kel
save "$o/pneumonia.dta", replace

***********************************************************************
* 2. HASIL UTAMA: tambahan Rp100 ekonomi menjadi apa, 2021-2025
***********************************************************************
use "$o/panel_nikel.dta", clear
keep if inlist(tahun, 2021, 2025)
sort kabupaten tahun
foreach v in pdrb_adhb krt_adhb pendapatan_daerah {
    by kabupaten: gen double d_`v' = `v'[2] - `v'[1]
}
by kabupaten: gen double pdrb_riil_naik = 100*(pdrb_adhk[2]/pdrb_adhk[1] - 1)
by kabupaten: gen double org_per_tahun  = 100*((belanja_org[2]/belanja_org[1])^(1/4) - 1)
gen double per100_belanja = 100*d_krt_adhb/d_pdrb_adhb
gen double per100_kas     = 100*d_pendapatan_daerah/d_pdrb_adhb
by kabupaten: keep if _n == 2
label variable pdrb_riil_naik "PDRB riil naik (%)"
label variable per100_belanja "Belanja warga per tambahan Rp100"
label variable per100_kas     "Kas daerah per tambahan Rp100"
label variable org_per_tahun  "Belanja riil per orang, naik per tahun (%)"

gsort -smelter per100_belanja
format pdrb_riil_naik per100_belanja per100_kas org_per_tahun %6.1f
list kabupaten smelter pdrb_riil_naik per100_belanja per100_kas org_per_tahun, noobs sepby(smelter) abbreviate(16)
tabstat org_per_tahun, by(smelter) statistics(mean) format(%5.2f) nototal

ceknilai per100_belanja "Halmahera Tengah"  0.845
ceknilai per100_belanja "Morowali"          3.293
ceknilai per100_belanja "Halmahera Selatan" 6.257
ceknilai per100_belanja "Morowali Utara"    9.577
ceknilai per100_belanja "Konawe"            17.820
ceknilai per100_belanja "Parigi Moutong"    56.525
ceknilai per100_belanja "Tolitoli"          62.568
export delimited kabupaten smelter pdrb_riil_naik per100_belanja per100_kas org_per_tahun using "$o/02_hasil_utama.csv", replace

* Grafik
gsort -per100_belanja
gen urut = _n
forvalues i = 1/7 {
    local nama = kabupaten[`i']
    label define urutan `i' "`nama'", modify
}
label values urut urutan
gen str12 teks = string(per100_belanja, "%5.1f")
twoway (bar per100_belanja urut if smelter==1, horizontal barwidth(.65) color("194 65 12")) ///
       (bar per100_belanja urut if smelter==0, horizontal barwidth(.65) color("154 163 174")) ///
       (scatter urut per100_belanja, msymbol(none) mlabel(teks) mlabposition(3) mlabcolor(black)), ///
       ylabel(1/7, valuelabel angle(0) nogrid) ytitle("") xlabel(none) xscale(range(0 72)) ///
       xtitle("Belanja warga dari tiap tambahan Rp100 ekonomi") ///
       legend(order(1 "Daerah smelter" 2 "Pembanding") rows(1) position(6)) ///
       graphregion(color(white)) plotregion(color(white))
graph export "$o/02_hasil_utama.png", replace width(1800)

***********************************************************************
* 3. UJI KETAHANAN: tahun awal dan akhir diganti
***********************************************************************
tempfile semua
local ada = 0
foreach p in "2021 2025" "2019 2025" "2020 2025" "2021 2024" "2022 2025" {
    local awal  : word 1 of `p'
    local akhir : word 2 of `p'
    use "$o/panel_nikel.dta", clear
    keep if inlist(tahun, `awal', `akhir')
    sort kabupaten tahun
    by kabupaten: gen double per100 = 100*(krt_adhb[2]-krt_adhb[1])/(pdrb_adhb[2]-pdrb_adhb[1])
    by kabupaten: gen double org    = 100*((belanja_org[2]/belanja_org[1])^(1/(`akhir'-`awal')) - 1)
    by kabupaten: keep if _n == 2
    * Penduduk 2019 tidak sebanding, jadi ukuran per orang dari 2019 dikosongkan
    if `awal' == 2019 replace org = .
    gen str5 periode = "_" + substr("`awal'",3,2) + substr("`akhir'",3,2)
    keep kabupaten smelter periode per100 org
    if `ada' append using "`semua'"
    save "`semua'", replace
    local ada = 1
}
reshape wide per100 org, i(kabupaten) j(periode) string
gsort -smelter per100_2125
format per100* org* %5.1f

display _newline "Belanja warga per tambahan Rp100"
list kabupaten per100_2125 per100_1925 per100_2025 per100_2124 per100_2225, noobs sepby(smelter) abbreviate(12)
display _newline "Belanja riil per orang, naik per tahun (%)"
list kabupaten org_2125 org_2025 org_2124 org_2225, noobs sepby(smelter) abbreviate(12)

* Pola utama: smelter selalu di bawah 20, pembanding selalu di atas 50
foreach t in 2125 1925 2025 2124 2225 {
    quietly count if (per100_`t' >= 20 & smelter == 1) | (per100_`t' <= 50 & smelter == 0)
    cek "Daerah yang menyimpang dari pola, periode `t'" `=r(N)' 0 0
}
export delimited using "$o/03_uji_ketahanan.csv", replace

***********************************************************************
* 4. ISI TIAP TAMBAHAN Rp100
***********************************************************************
use "$o/komponen.dta", clear
sort kabupaten tahun
foreach v in krt investasi net_ekspor {
    by kabupaten: gen double r_`v' = 100*(`v'_adhb[2]-`v'_adhb[1])/(pdrb_adhb[2]-pdrb_adhb[1])
}
by kabupaten: keep if _n == 2
gen double r_lainnya = 100 - r_krt - r_investasi - r_net_ekspor
gsort -smelter r_krt
format r_* %6.1f
list kabupaten smelter r_krt r_investasi r_net_ekspor r_lainnya, noobs sepby(smelter) abbreviate(14)
ceknilai r_net_ekspor "Halmahera Tengah" 50.106
ceknilai r_net_ekspor "Konawe"           69.109
export delimited kabupaten smelter r_krt r_investasi r_net_ekspor r_lainnya using "$o/04_isi_rp100.csv", replace
graph hbar (asis) r_krt r_investasi r_net_ekspor r_lainnya, over(kabupaten, sort(1) descending) stack ///
    bar(1, color("194 65 12")) bar(2, color("143 163 184")) bar(3, color("36 66 95")) bar(4, color("221 225 230")) ///
    legend(order(1 "Belanja warga" 2 "Investasi" 3 "Ekspor neto" 4 "Lainnya") rows(1) position(6)) ///
    ytitle("Isi tiap tambahan Rp100 ekonomi, 2021-2025") graphregion(color(white))
graph export "$o/04_isi_rp100.png", replace width(1800)

***********************************************************************
* 5. UJI SILANG DENGAN SURVEI BPS
***********************************************************************
use "$o/survei.dta", clear
* Tahun 2026 hanya ada di survei, jadi 7 baris memang tidak punya pasangan
merge 1:1 kabupaten tahun using "$o/panel_nikel.dta", keepusing(belanja_org)
drop _merge
keep if inlist(tahun, 2021, 2025)
sort kabupaten tahun
by kabupaten: gen double pdrb_per_tahun   = 100*((belanja_org[2]/belanja_org[1])^(1/4) - 1)
by kabupaten: gen double survei_per_tahun = 100*((pengeluaran_ribu[2]/pengeluaran_ribu[1])^(1/4) - 1)
by kabupaten: keep if _n == 2
gsort -smelter kabupaten
format pdrb_per_tahun survei_per_tahun %5.2f
list kabupaten smelter pdrb_per_tahun survei_per_tahun, noobs sepby(smelter) abbreviate(18)
export delimited kabupaten smelter pdrb_per_tahun survei_per_tahun using "$o/05_uji_survei.csv", replace

quietly summarize pdrb_per_tahun if smelter == 1
cek "Belanja per orang menurut PDRB, smelter" `=r(mean)' 3.338 0.01
quietly summarize pdrb_per_tahun if smelter == 0
cek "Belanja per orang menurut PDRB, pembanding" `=r(mean)' 3.765 0.01
quietly summarize survei_per_tahun if smelter == 1
cek "Belanja per orang menurut survei, smelter" `=r(mean)' 3.849 0.01
quietly summarize survei_per_tahun if smelter == 0
cek "Belanja per orang menurut survei, pembanding" `=r(mean)' 3.854 0.01

* Survei dengan tahun awal dan akhir lain
foreach p in "2019 2025" "2022 2025" "2021 2026" {
    local awal  : word 1 of `p'
    local akhir : word 2 of `p'
    use "$o/survei.dta", clear
    keep if inlist(tahun, `awal', `akhir')
    sort kabupaten tahun
    by kabupaten: gen double naik = 100*((pengeluaran_ribu[2]/pengeluaran_ribu[1])^(1/(`akhir'-`awal')) - 1)
    by kabupaten: keep if _n == 2
    display _newline "Survei BPS, `awal'-`akhir': kenaikan per tahun (%)"
    tabstat naik, by(smelter) statistics(mean min max) format(%5.2f) nototal
}

***********************************************************************
* 6. KAS DAERAH DAN DANA BAGI HASIL MINERBA
***********************************************************************
use "$o/kas_daerah.dta", clear
merge 1:1 kabupaten tahun using "$o/panel_nikel.dta", keepusing(pdrb_adhb) keep(match) nogenerate
gen double porsi_transfer = 100*tkdd/pendapatan
gen double kas_per_pdrb   = 100*pendapatan/pdrb_adhb
keep if inlist(tahun, 2021, 2025)
sort kabupaten tahun
by kabupaten: gen double kas_naik = 100*(pendapatan[2]/pendapatan[1] - 1)
replace kas_naik = . if tahun == 2021
gsort -smelter kabupaten tahun
format porsi_transfer kas_per_pdrb kas_naik %6.1f
list kabupaten tahun pendapatan porsi_transfer kas_per_pdrb kas_naik, noobs sepby(kabupaten) abbreviate(16)
ceknilai kas_naik "Halmahera Tengah" 117.957
export delimited kabupaten smelter tahun pendapatan pad tkdd porsi_transfer kas_per_pdrb kas_naik using "$o/06_kas_daerah.csv", replace

use "$o/panel_nikel.dta", clear
keep if tahun == 2025
keep kabupaten pdrb_adhb pendapatan_daerah
merge 1:1 kabupaten using "$o/dbh_minerba.dta", nogenerate
gen double dbh_2021 = iuran_2021 + royalti_2021
gen double dbh_2025 = iuran_2025 + royalti_2025
gen double kali      = dbh_2025/dbh_2021
gen double dbh_pdrb  = 100*dbh_2025/pdrb_adhb
gen double dbh_kas   = 100*dbh_2025/pendapatan_daerah
gsort -smelter -dbh_2025
format dbh_2021 dbh_2025 %8.1f
format kali dbh_kas %5.1f
format dbh_pdrb %5.2f
list kabupaten dbh_2021 dbh_2025 kali dbh_pdrb dbh_kas, noobs sepby(smelter)
ceknilai kali "Halmahera Tengah" 5.390
export delimited kabupaten smelter dbh_2021 dbh_2025 kali dbh_pdrb dbh_kas using "$o/06_dbh_minerba.csv", replace

***********************************************************************
* 7. PNEUMONIA BALITA
***********************************************************************
* Pada 2024-2025 hanya Palu dan Morowali yang memasukkan laporan RS dan klinik swasta,
* jadi kenaikan Morowali tidak boleh langsung dibaca sebagai dampak smelter.
use "$o/pneumonia.dta", clear
gen double per1000        = 1000*kasus/balita
gen double per1000_ringan = 1000*(kasus - kasus_berat)/balita
label variable per1000        "Kasus per 1.000 balita"
label variable per1000_ringan "Tanpa kasus berat, per 1.000 balita"
format per1000 per1000_ringan %5.1f
encode kabupaten, gen(kab)
tabulate kab tahun, summarize(per1000) means
tabulate kab tahun, summarize(per1000_ringan) means
tabulate kab tahun, summarize(kasus_berat) means
sort kabupaten tahun
by kabupaten: gen double kasus_kali = kasus[_N]/kasus[1]
list kabupaten kasus_kali if tahun == 2025, noobs
ceknilai kasus_kali "Morowali" 10.952
quietly summarize per1000 if kabupaten == "Morowali" & tahun == 2019
cek "Kasus per 1.000 balita, Morowali 2019" `=r(mean)' 8.42 0.01
quietly summarize per1000 if kabupaten == "Morowali" & tahun == 2025
cek "Kasus per 1.000 balita, Morowali 2025" `=r(mean)' 54.01 0.01
export delimited kabupaten smelter tahun balita kasus kasus_berat per1000 per1000_ringan using "$o/07_pneumonia.csv", replace

twoway (connected per1000 tahun if kabupaten=="Morowali",       color("194 65 12")   lwidth(thick)) ///
       (connected per1000 tahun if kabupaten=="Morowali Utara", color("227 154 107")) ///
       (connected per1000 tahun if kabupaten=="Tolitoli",       color("36 66 95")) ///
       (connected per1000 tahun if kabupaten=="Parigi Moutong", color("143 163 184")), ///
       ytitle("Kasus per 1.000 balita") xtitle("") xlabel(2019(1)2025) ylabel(0(20)80, angle(0)) ///
       legend(order(1 "Morowali" 2 "Morowali Utara" 3 "Tolitoli" 4 "Parigi Moutong") rows(1) position(6)) ///
       graphregion(color(white))
graph export "$o/07_pneumonia.png", replace width(1800)

display as result "SELESAI: Kajian Nikel"
log close

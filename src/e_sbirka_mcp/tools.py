"""Auto-generated MCP tools z OpenAPI specifikací.

Neupravuj ručně - regeneruj přes scripts/generate_tools.py.
Zdroje: doc.json (e-Legislativa), daver.json (e-Sbírka).
"""

from __future__ import annotations

from typing import Any

from .client import encode_path_param, request_bytes, request_json


TOOLS: list = []


def _register(fn):
    TOOLS.append(fn)
    return fn


# ======================================================================
# e-Legislativa API (zdroj: lever.json, api='eleg')
# ======================================================================


@_register
def vypis_ciselnik(kod_ciselniku: str) -> Any:
    """[e-Legislativa] vypise polozky ciselniku identifikovaneho kodem ciselniku"""
    query = None
    path = f"/ciselniky/{encode_path_param(kod_ciselniku)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_fragmentu() -> Any:
    """[e-Legislativa] Vypíše položky číselníku TypFragmentu"""
    query = None
    path = "/ciselniky/TypFragmentu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_vazby() -> Any:
    """[e-Legislativa] Vypíše položky číselníku TypVazby"""
    query = None
    path = "/ciselniky/TypVazby"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_vazby_odkazu() -> Any:
    """[e-Legislativa] Vypíšee položky číselníku TypVazbyOdkazu"""
    query = None
    path = "/ciselniky/TypVazbyOdkazu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_dokumentu() -> Any:
    """[e-Legislativa] Vypíše položky TypDokumentu"""
    query = None
    path = "/ciselniky/TypDokumentu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_procesu_navrhu() -> Any:
    """[e-Legislativa] Vypíše položky číselníku TypProcesuNavrhu"""
    query = None
    path = "/ciselniky/TypProcesuNavrhu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_podtyp_aktu() -> Any:
    """[e-Legislativa] Vypíše položky číselníku PodtypAktu"""
    query = None
    path = "/ciselniky/PodtypAktu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_udalosti(datum_cas_od: str | None = None) -> Any:
    """[e-Legislativa] Vrátí změny v číselníku typů událostí od data a času na vstupu"""
    query = {
        "datumCasOd": datum_cas_od,
    }
    path = "/ciselniky/TypUdalosti"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_definice_stavu(typ_stavu: str | None = None, instituce: str | None = None) -> Any:
    """[e-Legislativa] Výpis číselníku Definice stavu a StavPN"""
    query = {
        "typStavu": typ_stavu,
        "instituce": instituce,
    }
    path = "/ciselniky/DefiniceStavu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_overeni_obsahu() -> Any:
    """[e-Legislativa] Vypíše položky číselníku TypOvereniObsahu"""
    query = None
    path = "/ciselniky/TypOvereniObsahu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_konzumenta() -> Any:
    """[e-Legislativa] Výpis číselníku TypKonzumenta"""
    query = None
    path = "/ciselniky/TypKonzumenta"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_zakladni_typ_sady() -> Any:
    """[e-Legislativa] Vypíše položky číselniku ZakladniTypSady"""
    query = None
    path = "/ciselniky/ZakladniTypSady"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_autor_aktu() -> Any:
    """[e-Legislativa] Vypíše položky číselníku AutorAktu"""
    query = None
    path = "/ciselniky/AutorAktu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_druh_aktu() -> Any:
    """[e-Legislativa] Vypíše položky číselníku DruhAktu."""
    query = None
    path = "/ciselniky/DruhAktu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_instituce() -> Any:
    """[e-Legislativa] Vypíše položky číselníku Instituce."""
    query = None
    path = "/ciselniky/Instituce"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_podprostoru() -> Any:
    """[e-Legislativa] Vypíše typy podprostorů."""
    query = None
    path = "/ciselniky/TypPodprostoru"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_prostoru() -> Any:
    """[e-Legislativa] Vypíše typy prostorů."""
    query = None
    path = "/ciselniky/TypProstoru"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_verejne_definice_stavu() -> Any:
    """[e-Legislativa] Vypíše položky číselníku VerejneDefiniceStavu."""
    query = None
    path = "/ciselniky/VerejneDefiniceStavu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_vyjimky_zadosti_pm() -> Any:
    """[e-Legislativa] Vypíše typy žádostí o výjimku."""
    query = None
    path = "/ciselniky/TypVyjimkyZadostiPM"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ciselnik_typ_zakladatele_navrhu() -> Any:
    """[e-Legislativa] Vypíše typy zakladatelů návrhu"""
    query = None
    path = "/ciselniky/TypZakladateleNavrhu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_meta_ciselnik(kod_metaciselniku: str) -> Any:
    """[e-Legislativa] Vrací kolekci položek dynamického číselníku."""
    query = None
    path = f"/metaciselniky/{encode_path_param(kod_metaciselniku)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_detail_navrhu(navrh_id: int) -> Any:
    """[e-Legislativa] Vypíše pozadovane atributy navrhu. GET /navrh/{id}"""
    query = None
    path = f"/navrhy/{encode_path_param(navrh_id)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_prostory_navrhu(navrh_id: int) -> Any:
    """[e-Legislativa] Vypíše seznam prostorů návrhu"""
    query = None
    path = f"/navrhy/{encode_path_param(navrh_id)}/prostory"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_historii_navrhu(navrh_id: int) -> Any:
    """[e-Legislativa] Operace vypisuje u vybraného návrhu informace o proběhlých fázích (uvnitř fází pak stavech) a předáních mezi fázemi. V rámci operace jsou vraceny všechny informace chronologicky tak jak šly v čase od začátku až do aktuálního stavu."""
    query = None
    path = f"/navrhy/{encode_path_param(navrh_id)}/historie"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_sady_pozmenovacich_navrhu_podprostoru(podprostor_id: int, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Legislativa] Vypíše sady pozměnovacích návrhů v daném prostoru. /prostory/{prostorId}/sady-pn"""
    query = {
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = f"/podprostory/{encode_path_param(podprostor_id)}/sady-pn"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_uplatnene_pripominky_podprostoru(podprostor_id: int, f_vsechna_mista: bool | None = None, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Legislativa] Operace neobsahuje ani stránkování a ani filtrování, Vracíme záznamy dle nastaveni filtru f-vsechnaMista. Výsledky budou stránkovány. Poslední uplatněná sada připomínek je ta která má stav autorizace=1 a má nejvyšší číslo sady"""
    query = {
        "f-vsechnaMista": f_vsechna_mista,
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = f"/podprostory/{encode_path_param(podprostor_id)}/uplatnene-pripominky"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_doplnky_sady(sada_pn_id: int, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Legislativa] Vrací kolekci doplňků sady ?? zeptat LC"""
    query = {
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = f"/doplnek-sad/{encode_path_param(sada_pn_id)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_oduvodneni_pn(sada_pn_id: int, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Legislativa] Vrácí kolekci Oduvodneni k sade PN"""
    query = {
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = f"/oduvodneni-pn/sady-pn/{encode_path_param(sada_pn_id)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_pozmenovaci_navrhy_cp(sada_pn_id: int) -> Any:
    """[e-Legislativa] výpis PN pro státní rozpočet"""
    query = None
    path = f"/pn-ciselnych-polozek/sady-pn/{encode_path_param(sada_pn_id)}/seznam"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_pozmenovaci_navrhy(sada_pn_id: int, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Legislativa] Vrací kolekci pozměňovaciho návrhu"""
    query = {
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = f"/pozmenovaci-navrhy/sady-pn/{encode_path_param(sada_pn_id)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_detail_sady_pn(sada_pn_id: int) -> Any:
    """[e-Legislativa] Vypisuje detail sady PN"""
    query = None
    path = f"/sady-pn/{encode_path_param(sada_pn_id)}/detail"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_oduvodneni(sada_pripominek_id: int) -> Any:
    """[e-Legislativa] vypíše seznam odůvodnění pro zadanou vrstvu obsahu ?? zeptat LC"""
    query = None
    path = f"/oduvodneni/{encode_path_param(sada_pripominek_id)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_pripominkova_mista(f_id_podprostoru: int | None = None, f_nazev: str | None = None, f_typ_pripominkoveho_mista: str | None = None, f_je_ucastnik_stanovisek: bool | None = None, f_je_ucastnik_pr: bool | None = None) -> Any:
    """[e-Legislativa] Výpis seznamu připomínkových míst"""
    query = {
        "f-idPodprostoru": f_id_podprostoru,
        "f-nazev": f_nazev,
        "f-typPripominkovehoMista": f_typ_pripominkoveho_mista,
        "f-jeUcastnikStanovisek": f_je_ucastnik_stanovisek,
        "f-jeUcastnikPR": f_je_ucastnik_pr,
    }
    path = "/pripominkove-misto/pripominkova-mista"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_pripominkove_rizeni(podprostor_id: int) -> Any:
    """[e-Legislativa] Vypíše detail pripominkoveho rizeni."""
    query = None
    path = f"/pripominkova-rizeni/{encode_path_param(podprostor_id)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_pripominky(sada_pripominek_id: int) -> Any:
    """[e-Legislativa] Vypíše uživateli připomínky pro zadanou saduPripominek.Používá ji editor."""
    query = None
    path = f"/pripominky/{encode_path_param(sada_pripominek_id)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_sadu_pripominek(sada_pripominek_id: int) -> Any:
    """[e-Legislativa] Vypíše detail pripominkoveho rizeni."""
    query = None
    path = f"/sady-pripominek/{encode_path_param(sada_pripominek_id)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_souborove_dokumenty_prostoru(prostor_id: int, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Legislativa] Vypíše verze souborových dokumentů v daném prostoru. /prostory/{prostorId}/souborove-dokumenty"""
    query = {
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = f"/prostory/{encode_path_param(prostor_id)}/souborove-dokumenty"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_verze_souboroveho_dokumentu(id: int, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Legislativa] Vypíše verze souborového dokumentu. GET /souborove-dokumenty/{id}/verze"""
    query = {
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = f"/souborove-dokumenty/{encode_path_param(id)}/verze"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_verzi_souboroveho_dokumentu(id_verze_souborovy_dokument: int) -> Any:
    """[e-Legislativa] Vypíše atributy souborového dokumentu. GET /souborove-dokumenty/{id}"""
    query = None
    path = f"/souborove-dokumenty/{encode_path_param(id_verze_souborovy_dokument)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vrat_obsah_souboroveho_dokumentu(souborovy_dokument_id: int, druh_obsahu: str, verze_souboroveho_dokumentu_id: int | None = None) -> dict[str, Any]:
    """[e-Legislativa] Vrátí obsah verze souborového dokumentu pro zadaný druhObsahu. V případě zadání verzeSouborovehoDokumentuId vrátí požadovanou verzi, v případě nezadání vrátí aktuální verzi daného dokumentu."""
    query = {
        "verzeSouborovehoDokumentuId": verze_souboroveho_dokumentu_id,
    }
    path = f"/souborove-dokumenty/{encode_path_param(souborovy_dokument_id)}/{encode_path_param(druh_obsahu)}"
    return request_bytes("eleg", "GET", path, query=query)


@_register
def vrat_obsah_verze_souboroveho_dokumentu(verze_souboroveho_dokumentu_id: int, druh_obsahu: str) -> dict[str, Any]:
    """[e-Legislativa] Vrátí obsah souborového dokumentu souborovyDokumentId pro zadaný druhObsahu."""
    query = None
    path = f"/souborove-dokumenty/verze-souboroveho-dokumentu/{encode_path_param(verze_souboroveho_dokumentu_id)}/{encode_path_param(druh_obsahu)}"
    return request_bytes("eleg", "GET", path, query=query)


@_register
def vypis_ucinnosti_predpisu(vrstva_obsahu_id: int, vrstva_navrhu_id: int | None = None) -> Any:
    """[e-Legislativa] vrací všechny účinnosti pouzite v danem navrhu (tj. ucinnosti právního aktu a účinnosti UZ)"""
    query = {
        "vrstvaNavrhuId": vrstva_navrhu_id,
    }
    path = f"/ucinnosti-predpisu/vrtsvy-obsahu/{encode_path_param(vrstva_obsahu_id)}/ucinnosti-predpisu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ucinnost_vrstvy_navrhu(vrstva_navrhu_id: int) -> Any:
    """[e-Legislativa] vrací pole identifikátoru účinnosti konkrétneho dokumentu (vrstvy obsahu)"""
    query = None
    path = f"/ucinnosti-predpisu/{encode_path_param(vrstva_navrhu_id)}/ucinnosti-vrstvy-navrhu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ucinnost(ucinnost_id: int | None = None) -> Any:
    """[e-Legislativa] Nebylo vyplněno."""
    query = {
        "ucinnostId": ucinnost_id,
    }
    path = "/ucinnosti-predpisu/ucinnostId"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_ucinnosti_vychozi_vrstvy_obsahu(vrstva_obsahu_id: int) -> Any:
    """[e-Legislativa] vrací všechny účinnosti pouzite v dané vrstvě obsahu"""
    query = None
    path = f"/ucinnosti-predpisu/vychozi-vrtsva-obsahu/{encode_path_param(vrstva_obsahu_id)}/ucinnosti"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_detail_vrstvy_navrhu(vrstva_navrhu_id: int) -> Any:
    """[e-Legislativa] Vrací základní atributy vrstvy návrhu."""
    query = None
    path = f"/vrstvy-navrhu/{encode_path_param(vrstva_navrhu_id)}/detail"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_obsah_vrstvy_navrhu(vrstva_navrhu_id: int) -> Any:
    """[e-Legislativa] Vypíše obsah zvolené vrstvy návrhu - v prípade, že bude uvedený, tak kolekce vrstev obsahu bude vyfiltrovana podla toho, ci obsahuje/neobsahuje nejaky novelizacni bod"""
    query = None
    path = f"/vrstvy-navrhu/{encode_path_param(vrstva_navrhu_id)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_souvisejici_dokumenty_navrhu(vrstva_navrhu_id: int, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Legislativa] Vrácí kolekci souvisejícich dokumentů vrstvy návrhu. defaultní řazení: +nazev"""
    query = {
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = f"/vrstvy-navrhu/{encode_path_param(vrstva_navrhu_id)}/souvisejici-dokumenty-navrhu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_vrstvy_navrhu(navrh_id: int | None = None, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None, f_je_aktualni: bool | None = None) -> Any:
    """[e-Legislativa] Vrací kolekci vrstev návrhu. Defaultní razení: +nazev"""
    query = {
        "navrhId": navrh_id,
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
        "f-jeAktualni": f_je_aktualni,
    }
    path = "/vrstvy-navrhu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_metadata_vrstvy_navrhu(vrstva_navrhu_id: int) -> Any:
    """[e-Legislativa] Vrací metadata návrhu v dané vrstvě."""
    query = None
    path = f"/vrstvy-navrhu/{encode_path_param(vrstva_navrhu_id)}/metadata"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_pravni_predpisy_navrhu(vrstva_navrhu_id: int, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Legislativa] Vrací kolekci souvisejícich dokumentů vrstvy návrhu. defaultní řazení: +nazev"""
    query = {
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = f"/vrstvy-navrhu/{encode_path_param(vrstva_navrhu_id)}/pravvni-predpisy-navrhu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_vrstvu_obsahu(vrstva_obsahu_id: int) -> Any:
    """[e-Legislativa] ?? zeptat LC"""
    query = None
    path = f"/vrstvy-obsahu/{encode_path_param(vrstva_obsahu_id)}"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_fragment_vrstvy_obsahu(vrstva_obsahu_id: int, fragment_id: int | None = None) -> Any:
    """[e-Legislativa] Nebylo vyplněno."""
    query = {
        "fragmentId": fragment_id,
    }
    path = f"/vrstvy-obsahu/vrstvy-obsahu/{encode_path_param(vrstva_obsahu_id)}/obsah-fragmentu"
    return request_json("eleg", "GET", path, query=query)


@_register
def vypis_detail_vrstvy_obsahu(vrstva_obsahu_id: int, vrstva_navrhu_id: int) -> Any:
    """[e-Legislativa] Nebylo vyplněno."""
    query = None
    path = f"/vrstvy-obsahu/vrstvy-navrhu/{encode_path_param(vrstva_navrhu_id)}/vrstvy-obsahu/{encode_path_param(vrstva_obsahu_id)}/detail"
    return request_json("eleg", "GET", path, query=query)


@_register
def vyhledej_pravni_akt_rozsirene(body: dict[str, Any] | None = None) -> Any:
    """[e-Legislativa] Nebylo vyplněno."""
    query = None
    path = "/vyhledavani/pravni-akt-rozsirene"
    return request_json("eleg", "POST", path, query=query, body=body)


@_register
def vyhledej_vecny_zamer_rozsirene(body: dict[str, Any] | None = None) -> Any:
    """[e-Legislativa] Nebylo vyplněno."""
    query = None
    path = "/vyhledavani/vecny-zamer-rozsirene"
    return request_json("eleg", "POST", path, query=query, body=body)


@_register
def vyhledej_legislativni_zamer_rozsirene(body: dict[str, Any] | None = None) -> Any:
    """[e-Legislativa] Nebylo vyplněno."""
    query = None
    path = "/vyhledavani/legislativni-zamer-rozsirene"
    return request_json("eleg", "POST", path, query=query, body=body)


# ======================================================================
# e-Sbírka API (zdroj: daver.json, api='esbirka')
# ======================================================================


@_register
def vypis_castku(kod_sbirky: str, rok: int, cislo: str) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/castky/{encode_path_param(kod_sbirky)}/{encode_path_param(rok)}/{encode_path_param(cislo)}"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_redakcni_opravy_dokumentu_sbirky_v_castce(kod_sbirky: str, rok: int, cislo: str) -> Any:
    """[e-Sbírka] Vypíše redakční opravy právních aktů vyhlášených v částce."""
    query = None
    path = f"/castky/{encode_path_param(kod_sbirky)}/{encode_path_param(rok)}/{encode_path_param(cislo)}/opravy"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_schemata_konceptu() -> Any:
    """[e-Sbírka] Řadit podle kodu záznamu vzestupně."""
    query = None
    path = "/czechvoc-schemata-konceptu"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_stavy_konceptu() -> Any:
    """[e-Sbírka] Řadit podle kodu záznamu vzestupně."""
    query = None
    path = "/czechvoc-stavy-konceptu"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_typy_definic_terminu() -> Any:
    """[e-Sbírka] Řadit podle kodu záznamu vzestupně."""
    query = None
    path = "/czechvoc-typy-definic-terminu"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_typy_poznamek() -> Any:
    """[e-Sbírka] Řadit podle kodu záznamu vzestupně."""
    query = None
    path = "/czechvoc-typy-poznamek"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_typy_vazeb_souvisejici_termin() -> Any:
    """[e-Sbírka] Řadit podle kodu záznamu vzestupně."""
    query = None
    path = "/czechvoc-typy-vazeb-souvisejici-termin"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_podtypy_aktu() -> Any:
    """[e-Sbírka] Načte všechny záznamy z číselníku podtyp aktu. Řadit podle kodu záznamu vzestupně."""
    query = None
    path = "/podtypyaktu"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_typy_aktu() -> Any:
    """[e-Sbírka] Vrátí všechny záznamy z číselníku CisTypAktu. Řadit podle kodu záznamu vzestupně."""
    query = None
    path = "/typy-aktu"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_typy_dokumentu() -> Any:
    """[e-Sbírka] Řadit podle kodu záznamu vzestupně. Vypise obsah ciselniku TypDokumentu"""
    query = None
    path = "/typy-dokumentu"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_typy_fragmentu() -> Any:
    """[e-Sbírka] Řadit podle kodu záznamu vzestupně."""
    query = None
    path = "/typy-fragmentu"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_nabidku_jednoducheho_vyhledavani_czech_voc(text: str | None = None, max_pocet: int | None = None) -> Any:
    """[e-Sbírka] Pouze pro CzechVOC. Řazeno je  implicitně dle relevance nalezených záznamů (fulltext)."""
    query = {
        "text": text,
        "maxPocet": max_pocet,
    }
    path = "/czechvoc-jednoducha-vyhledavani/nabidka"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_jednoduche_vyhledavani_czech_voc(body: dict[str, Any] | None = None) -> Any:
    """[e-Sbírka] Pouze pro CzechVOC. Pro popis řazení viz operace vypisRozsireneVyhledavani."""
    query = None
    path = "/czechvoc-jednoducha-vyhledavani"
    return request_json("esbirka", "POST", path, query=query, body=body)


@_register
def vypis_koncept(kod_schematu_konceptu: str, klic: int) -> Any:
    """[e-Sbírka] Pro CzechVOC i EuroVOC. Načte detail konceptu v daném rejstříku. Vrácena jsou pouze data týkající se konceptu v daném rejstříku i za předpokladu, že je koncept zařazen ve více než jednom rejstříku"""
    query = None
    path = f"/czechvoc-koncepty/{encode_path_param(kod_schematu_konceptu)}/{encode_path_param(klic)}"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_dokumenty_sbirky_dle_asociace_czech_voc(body: dict[str, Any] | None = None) -> Any:
    """[e-Sbírka] Pouze pro CzechVOC. Vypíše dokumenty sbírky asociované k pojmu pomocí indexační vazby. K dispozici pouze na pojmech Věcného rejstříku."""
    query = None
    path = "/czechvoc-koncepty/asociace/dokumenty-sbirky"
    return request_json("esbirka", "POST", path, query=query, body=body)


@_register
def vypis_dokumenty_sbirky_dle_vyskytu(body: dict[str, Any] | None = None) -> Any:
    """[e-Sbírka] Pouze pro CzechVOC. Vypíše dokumenty sbírky kde se vyskytuje pojem pomocí výskytové vazby. K dispozici pouze na pojmech Pojmového rejstříku."""
    query = None
    path = "/czechvoc-koncepty/vyskyty/dokumenty-sbirky"
    return request_json("esbirka", "POST", path, query=query, body=body)


@_register
def vypis_zneni_dokumentu_sbirky_dle_vyskytu(body: dict[str, Any] | None = None) -> Any:
    """[e-Sbírka] Pouze pro CzechVOC. Vypíše znění dokumenty sbírky kde se vyskytuje pojem pomocí výskytové vazby. K dispozici pouze na pojmech Pojmového rejstříku."""
    query = None
    path = "/czechvoc-koncepty/vyskyty/zneni"
    return request_json("esbirka", "POST", path, query=query, body=body)


@_register
def vypis_pravni_oblasti() -> Any:
    """[e-Sbírka] Pouze pro CzechVOC. Vypíše horní dvě úrovně právních oblastí. Tedy například: - Ústavní právo - Stát, Třetí úroveň již nevypisuje. Například: - Státní symboly"""
    query = None
    path = "/czechvoc-pravni-oblasti"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_rejstrik_koren_czech_voc(kod_schematu_konceptu: str) -> Any:
    """[e-Sbírka] Pro CzechVOC i EuroVOC. Načte seznam kořenových (bez nadřazeného uzlu) pojmů z CzechVocu dle fazetového filtru pro dané schéma. Pro fazetový filtr platí stejná pravidla jako pro fazetový filtr na vyhledávání právních aktů. Jsou načteny všechny záznamy na dané úrovni. Zatím pouze pro pojmový a věcný rejstřík/schéma."""
    query = None
    path = f"/czechvoc-rejstriky/{encode_path_param(kod_schematu_konceptu)}"
    return request_json("esbirka", "POST", path, query=query)


@_register
def vypis_rejstrik_czech_voc(kod_schematu_konceptu: str, nadrazeny_koncept_klic: int) -> Any:
    """[e-Sbírka] Pro CzechVOC i EuroVOC. Stejně jako pro vypisKonceptyInfoKoren, ale pro přímé potomky nějakého uzlu."""
    query = None
    path = f"/czechvoc-rejstriky/{encode_path_param(kod_schematu_konceptu)}/{encode_path_param(nadrazeny_koncept_klic)}"
    return request_json("esbirka", "POST", path, query=query)


@_register
def vypis_rozsirene_vyhledavani_czech_voc(body: dict[str, Any] | None = None) -> Any:
    """[e-Sbírka] Pouze pro CzechVOC. Řazeno je  implicitně dle relevance nalezených záznamů (fulltext). Klient zašle řazení v podpobě: '-relevance'. Pokud není fulltextové vyhledávání vyplněno, řadí se podle abecedy vzestupně. Klient zašle řazení '+abc'."""
    query = None
    path = "/czechvoc-rozsirena-vyhledavani"
    return request_json("esbirka", "POST", path, query=query, body=body)


@_register
def vypis_detail_dokumentu_sbirky(stale_url: str, odkaz_id: int | None = None) -> Any:
    """[e-Sbírka] Slouží k načtení informací o aktuálně zobrazovaném předpisu. Tato metoda má velký vliv na subjektivní rychlost zobrazení ze strany uživatele."""
    query = {
        "odkazId": odkaz_id,
    }
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_citizen_summary_novel(stale_url: str) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/citizen-summary"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_duvodove_zpravy_novel(stale_url: str) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/duvodove-zpravy"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_historii(stale_url: str) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/historie"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_dalsi_informace(stale_url: str) -> Any:
    """[e-Sbírka] Metoda pro načtení informací pro záložku Další informace"""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/dalsi-informace"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_zrusujici_nalezy_ustavniho_soudu(stale_url: str) -> Any:
    """[e-Sbírka] Vypíše seznam dokumentů sbírky, které jsou rušícími nálezy ústavního soudu předaného právního aktu. Vypisuje se v souvislosti s důvodovou zprávou."""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/zrusujici-nalezy-ustavniho-soudu"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_novelizace_a_derogace(stale_url: str, fragment_id: int) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/fragmenty/{encode_path_param(fragment_id)}/novelizace-a-derogace"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_souvislosti(stale_url: str) -> Any:
    """[e-Sbírka] Načte počty předpisů a typy souvislostí pro tento předpis"""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/souvislosti"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_ostatni_kontextove_informace(stale_url: str, fragment_id: int) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/fragmenty/{encode_path_param(fragment_id)}/ostatni-kontextove-informace"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_zneni_souvislosti(stale_url: str, typ_souvislosti: str, souvisejici_stale_url: str) -> Any:
    """[e-Sbírka] Načte znění odkazovaných právních aktů v souvislostech v části ostatniDokumentySbirky. Pozn. nejsem si jist, jestli se nedá zjednodušit odkazování na tyto znění:  - staleUrl - identifikuje pravni akt, pro který byla souvislost vypisovana  - typSouvislosti - identifikuje jaký typ souvislosti byl zobrazen  - souvisejiciStaleUrl - identifikuje související právní akt, pro který se mají související znění vypsat"""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/souvislosti/{encode_path_param(typ_souvislosti)}/{encode_path_param(souvisejici_stale_url)}"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_odkazy_ke_stazeni_zneni(stale_url: str) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/odkazy-ke-stazeni"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_vykladova_stanoviska(stale_url: str, fulltext_jedno_ze_slov: str | None = None, fulltext_vsechna_slova: str | None = None, fulltext_uvedena_fraze: str | None = None) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = {
        "fulltextJednoZeSlov": fulltext_jedno_ze_slov,
        "fulltextVsechnaSlova": fulltext_vsechna_slova,
        "fulltextUvedenaFraze": fulltext_uvedena_fraze,
    }
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/vykladova-stanoviska"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_vykladova_stanoviska_fragmentu(stale_url: str, fragment_id: int) -> Any:
    """[e-Sbírka] Vypíše výkladová stanoviska pro daný fragment."""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/fragmenty/{encode_path_param(fragment_id)}/vykladova-stanoviska"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_nova_zmenena_zneni_pravnich_predpisu(datum_cas_odberu_od: str | None = None, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = {
        "datumCasOdberuOd": datum_cas_odberu_od,
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = "/dokumenty-sbirky/zmeny-zneni"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_depublikovana_zneni_pravnich_predpisu(datum_cas_odberu_od: str | None = None, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = {
        "datumCasOdberuOd": datum_cas_odberu_od,
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = "/dokumenty-sbirky/depublikovana-zneni"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_nabidku_ustanoveni(stale_url: str, text: str | None = None, max_pocet: int | None = None) -> Any:
    """[e-Sbírka] Nabídka ustanovení dle kapitoly 6.2.1.2 Našeptávač jednoduchého vyhledávání. Umožňuje vyhledávat ustanovení na znění právního aktu."""
    query = {
        "text": text,
        "maxPocet": max_pocet,
    }
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/nabidka-ustanoveni"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_fragmenty(stale_url: str, cislo_stranky: int | None = None, fulltext_jedno_ze_slov: str | None = None, fulltext_vsechna_slova: str | None = None, fulltext_uvedena_fraze: str | None = None) -> Any:
    """[e-Sbírka] Načte fragmenty předpisu. Tato metoda má velký vliv na subjektivní rychlost zobrazení ze strany uživatele. Pokud je zadán i některý fulltextový parametr, provede hledání ve znění dokumentu. fulltextJednoZeSlov - využito při ručním vyhledávání v obsahu znění, pro vyznačení výsledků z jednoduchého vyhledávání, nebo pro vyznačení výsledků rozšířeného vyhledávání fulltextVsechnaSlova - využito pouze pro vyznačení výsledků rozšířeného vyhledávání fulltextUvedenaFraze - využito pouze pro vyznačení výsledků rozšířeného vyhledávání fulltextNeobsahujeSlova - využito pouze pro vyznačení výsledků rozšířeného vyhledávání"""
    query = {
        "cisloStranky": cislo_stranky,
        "fulltextJednoZeSlov": fulltext_jedno_ze_slov,
        "fulltextVsechnaSlova": fulltext_vsechna_slova,
        "fulltextUvedenaFraze": fulltext_uvedena_fraze,
    }
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/fragmenty"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_fragmenty_citizen_summary(stale_url: str, cislo_stranky: int | None = None, fulltext_jedno_ze_slov: str | None = None, fulltext_vsechna_slova: str | None = None, fulltext_uvedena_fraze: str | None = None) -> Any:
    """[e-Sbírka] Načte fragmenty shrnutí. Pokud je zadán i některý fulltextový parametr, provede hledání ve znění dokumentu. fulltextJednoZeSlov - využito při ručním vyhledávání v obsahu znění, pro vyznačení výsledků z jednoduchého vyhledávání, nebo pro vyznačení výsledků rozšířeného vyhledávání fulltextVsechnaSlova - využito pouze pro vyznačení výsledků rozšířeného vyhledávání fulltextUvedenaFraze - využito pouze pro vyznačení výsledků rozšířeného vyhledávání fulltextNeobsahujeSlova - využito pouze pro vyznačení výsledků rozšířeného vyhledávání"""
    query = {
        "cisloStranky": cislo_stranky,
        "fulltextJednoZeSlov": fulltext_jedno_ze_slov,
        "fulltextVsechnaSlova": fulltext_vsechna_slova,
        "fulltextUvedenaFraze": fulltext_uvedena_fraze,
    }
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/citizen-summary/fragmenty"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_fragmenty_duvodove_zpravy(stale_url: str, cislo_stranky: int | None = None, fulltext_jedno_ze_slov: str | None = None, fulltext_vsechna_slova: str | None = None, fulltext_uvedena_fraze: str | None = None) -> Any:
    """[e-Sbírka] Načte fragmenty důvodové zprávy. Pokud je zadán i některý fulltextový parametr, provede hledání ve znění dokumentu. fulltextJednoZeSlov - využito při ručním vyhledávání v obsahu znění, pro vyznačení výsledků z jednoduchého vyhledávání, nebo pro vyznačení výsledků rozšířeného vyhledávání fulltextVsechnaSlova - využito pouze pro vyznačení výsledků rozšířeného vyhledávání fulltextUvedenaFraze - využito pouze pro vyznačení výsledků rozšířeného vyhledávání fulltextNeobsahujeSlova - využito pouze pro vyznačení výsledků rozšířeného vyhledávání"""
    query = {
        "cisloStranky": cislo_stranky,
        "fulltextJednoZeSlov": fulltext_jedno_ze_slov,
        "fulltextVsechnaSlova": fulltext_vsechna_slova,
        "fulltextUvedenaFraze": fulltext_uvedena_fraze,
    }
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/duvodova-zprava/fragmenty"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_fragmenty_souvisejiciho_dokumentu(stale_url: str, souvisejici_dokument_id: int, cislo_stranky: int | None = None) -> Any:
    """[e-Sbírka] Načte fragmenty souvisejícího strukturovaného dokumentu - obecné strukturované přílohy nebo výkladového stanoviska. staleUrl - stálé URL právního akty, který souvisí se souvisejícím dokumentem id - identifikátor souvisejícího dokumentu"""
    query = {
        "cisloStranky": cislo_stranky,
    }
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/souvisejici-dokumenty/{encode_path_param(souvisejici_dokument_id)}/fragmenty"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_id_dokumentu_sbirky(stale_url: str) -> Any:
    """[e-Sbírka] Přeloží stálé URL na ID DokumentuSbirky s případným vyhodnocením, aktuálního znění, a odkazovaného ustanovení z jiného než aktuálního znění."""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/id"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_konsolidacni_konflikty(stale_url: str, fragment_id: int) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/fragmenty/{encode_path_param(fragment_id)}/konsolidacni-konflikty"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_upozorneni(stale_url: str, fragment_id: int) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/dokumenty-sbirky/{encode_path_param(stale_url)}/fragmenty/{encode_path_param(fragment_id)}/upozorneni"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_obsah_souboroveho_dokumentu(id: int, druh_obsahu: str, operace: str, nazev_souboru: str) -> dict[str, Any]:
    """[e-Sbírka] Provede stažení či zobrazení souboru uživateli. Stažení souboru nastaví Content-Disposition - attachment. Zobrazení souboru nastaví Content-Disposition - inline. Oba nastaví platný filename a konkrétní Content-Type obsahu (např. application/pdf. Ne však univerzální application/octet-stream). Příklad: Content-Disposition: inline;filename=UrlEncodedNazevSouboru.pdf Content-Type: application/pdf;charset=UTF-8 Jméno souboru se nastavuje kvůli bugu v IE11, které v některých případech ignoruje content-disposition a pojmenuje soubor podle poslední části cesty URL. Např. při operaci uložit jako, nebo pokud je zobrazeno PDF přímo v browseru a provede se uložení daného PDF Příklad:  /soubor/123456/ZOBRAZ/UrlEncodedNazevSouboru.pdf"""
    query = None
    path = f"/souborove-dokumenty/{encode_path_param(id)}/{encode_path_param(druh_obsahu)}/{encode_path_param(operace)}/{encode_path_param(nazev_souboru)}"
    return request_bytes("esbirka", "GET", path, query=query)


@_register
def vypis_overene_zneni(dokument_id: int) -> dict[str, Any]:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/stahni/overene-zneni/{encode_path_param(dokument_id)}"
    return request_bytes("esbirka", "GET", path, query=query)


@_register
def vypis_pravne_zavazne_zneni(dokument_id: int, format_souboru: str) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/stahni/pravne-zavazne-zneni/{encode_path_param(dokument_id)}/{encode_path_param(format_souboru)}"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_uplne_zneni_editoru_elegislativy(dokument_id: int) -> dict[str, Any]:
    """[e-Sbírka] Vrátí úplné znění pro offline editaci v Editoru e-Legislativy ve formátu ESB. Bude voláno v návaznosti na atributu OdkazyKeStazeniZneni.odkazXml."""
    query = None
    path = f"/stahni/uplne-zneni-editoru-elegislativy/{encode_path_param(dokument_id)}"
    return request_bytes("esbirka", "GET", path, query=query)


@_register
def vypis_pravne_zavazne_uplna_zneni(dokument_id: int, metadata_dokumentu_id: int) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/stahni/pravne-zavazne-uplna-zneni/{encode_path_param(dokument_id)}/{encode_path_param(metadata_dokumentu_id)}"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_pravne_zavazne_zneni_vcetne_uplnych(dokument_id: int) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/stahni/pravne-zavazne-zneni-vcetne-uplnych/{encode_path_param(dokument_id)}"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_souvisejici_dokument(dokument_id: int, format_souboru: str, typ_dokumentu: str) -> Any:
    """[e-Sbírka] Nebylo vyplněno."""
    query = None
    path = f"/stahni/souvisejici-dokumenty/{encode_path_param(dokument_id)}/{encode_path_param(format_souboru)}/{encode_path_param(typ_dokumentu)}"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_roky() -> Any:
    """[e-Sbírka] Tato metoda načte seznam let, od roku 1918 (asi by bylo vhodné udělat v backendu konfigurovatelné) do aktuálního roku v závislosti na daném filtru. Fazetový filtr podporuje pouze filtraci přes sbírky. Roky, které neobsahují dle předaného filtru žádné předpisy budou vraceny jako deaktivované. Řadit podle čísla roku sestupně."""
    query = None
    path = "/chronologicke-rejstriky/roky"
    return request_json("esbirka", "POST", path, query=query)


@_register
def vypis_dokumenty_sbirky_po_mesicich(body: dict[str, Any] | None = None) -> Any:
    """[e-Sbírka] Informace o řazení je uvedena v poznámce výstupního DTO. Fazetový filtr podporuje pouze: - Věcný rejstřík  - Typ právního aktu  - Rozsah dat"""
    query = None
    path = "/chronologicke-rejstriky/dokumenty-sbirky-po-mesicich"
    return request_json("esbirka", "POST", path, query=query, body=body)


@_register
def vypis_castky_po_mesicich(body: dict[str, Any] | None = None) -> Any:
    """[e-Sbírka] Informace o řazení je uvedena v poznámce výstupního DTO Fazetový filtr podporuje pouze filtraci přes: - Věcný rejstřík - Typ právního aktu - Rozsah dat"""
    query = None
    path = "/chronologicke-rejstriky/castky-po-mesicich"
    return request_json("esbirka", "POST", path, query=query, body=body)


@_register
def vypis_rejstrik(typ_rejstriku: str, razeni: list[str] | None = None, start: int | None = None, pocet: int | None = None) -> Any:
    """[e-Sbírka] Načte seznam předpisů se stránkováním a řazením pro předaný TypRejstriku. TypRejstriku určuje o jaký rejstřík (seznam právních aktů) se jedná: - pro TypRejstriku.ZRUSENE_PRAVNI_AKTY - vypíše (aktuálně) zrušené právní akty. - pro TypRejstriku.VYHLASENE_PRAVNI_AKTY - vypíše (aktuálně) vyhlášené právní akty. - pro TypRejstriku.UCINNE_PRAVNI_AKTY - vypíše (aktuálně) účinné právní akty. Neumožňuje vyhledavání ani filtraci přes fazety. Každý rejstřík zobrazuje právní akty za posledních 7 dní, přičemž vždy minimálně posledních 30 právních aktů. Z UI přijde informace o řazení dle následujících pravidel: - pro TypRejstriku.ZRUSENE_PRAVNI_AKTY - se řadí dle data zrušení sestupně. - pro TypRejstriku.VYHLASENE_PRAVNI_AKTY - se řadí dle data vyhlášení sestupně. - pro TypRejstriku.UCINNE_PRAVNI_AKTY - se řadí dle data účinnosti sestupně."""
    query = {
        "razeni": razeni,
        "start": start,
        "pocet": pocet,
    }
    path = f"/rejstriky/{encode_path_param(typ_rejstriku)}"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_sadu_dokumentu() -> Any:
    """[e-Sbírka] Vrátí sady dokumentů včetně grupování do 'Sbírka zákonů' pro jednotlivé sbírky zákonů a 'Úřední list' pro jednotlivé úřední listy, obdobně jako v případě fasety sbírka"""
    query = None
    path = "/sady-dokumentu"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_sbirku() -> Any:
    """[e-Sbírka] Řadit podle ID záznamu vzestupně."""
    query = None
    path = "/sbirky"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_jednoduche_vyhledavani(body: dict[str, Any] | None = None) -> Any:
    """[e-Sbírka] Pro popis řazení viz operace vypisRozsireneVyhledavani"""
    query = None
    path = "/jednoducha-vyhledavani"
    return request_json("esbirka", "POST", path, query=query, body=body)


@_register
def vypis_nabidku_jednoducheho_vyhledavani(text: str | None = None, max_pocet: int | None = None) -> Any:
    """[e-Sbírka] Slouží k načtení autocomplete výsledků jednoduchého vyhledávání právních aktů a pojmů CzechVoc. Čísla právních aktů a jejich ustanovení pro všechny právní akty (včetně novel). - U čísel právního aktu bude možné uvést pouze číslo nebo také sbírku (tedy ostatní částí citace např. Zákon 40/2009 Sb. (s tečkou i bez tečky na konci). - U jednotlivých ustanovení bude možné zadat sekvenci „paragraf/článek, odstavec, písmeno, bod“, která musí být přesná a v uvedeném pořadí (a tedy jedinečná, např. 40/2009) v následujícím formátu: „paragraf/p/§ <číslo paragrafu> (resp. „článek/čl <číslo článku)> „odstavec/odst/o <číslo odstavce>“ „písmeno/písm/pism <písmeno odstavce>“ - „bod/b <pořadí bodu písmena>“ Názvy právních aktů a všechny alternativní názvy (včetně aliasů). Pojmy slovníku CzechVOC. U specifikace ustanovení mohou nebo nemusí být za specifikací uvedeny tečky, závorky nebo mezery např. „p 15“ bude vyhodnoceno totožně jako „p.15“, a dále mezi jednotlivými parametry mohou nebo nemusí být uvedeny pravé závorky nebo čárky, např. „40/2009, §15)“ bude vyhodnoceno totožně jako 40/2009 §15. Řazení dle relevance právních aktů - Nabídka nalezených právních aktů bude seřazena dle relevance vyhledávaného textu k hodnotám obsaženým v metadatech právních aktů, v následujícím pořadí: - Úplné číslo právního aktu (bez nebo s označením sbírky) - Název právního aktu (nebo část textu) - Zkrácený název právního aktu (nebo část textu) - Alternativní názvy právního aktu (nebo část textu) řazení pojmy CzechVOC - Nabídka nalezených pojmů bude seřazena dle relevance nalezených pojmů k vyhledávanému textu (části textu).  Pokud je nalezen právní akt vícekrát (např. přes název a alternatiní název), zobrazí se zde pouze jednou. Parametr maxPocet udává počet vracených záznamů pro právní akty i pojmy CzechVOC zároveň. V případě lichého čísla má být právních aktů o jeden více než pojmů CzechVOC. Pokud je právních aktů nalezeno méně než polovina (+1) má být seznam doplněn pojmy CzechVOC do počtu 15. Obdobně pokud je pojmů CzechVOC nalezena méně než polovina, má být doplněn právními akty. Příklad pro maxPocet = 15: 8 právních aktů + 7 pojmů CzechVOC - bylo nalezeno stejně nebo více než 8 právních aktů a stejně nebo více než 7 pojmů CzechVOC 0 právních aktů + 0 pojmů CzechVOC - nebyl nalezen žádný právní akt ani pojem CzechVOC 15 právních aktů + 0 pojmů CzechVOC - pouze pokud nebyl nalezen  žádný pojem CzechVOC 0 právích aktů + 15 pojmů CzechVOC - pouze pokud nebyl nalezen žádný právní akt."""
    query = {
        "text": text,
        "maxPocet": max_pocet,
    }
    path = "/jednoducha-vyhledavani/nabidka"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_zneni_a_souvisejici_dokumenty_jednoducheho_vyhledavani(body: dict[str, Any] | None = None) -> Any:
    """[e-Sbírka] Vypíše znění a související dokumenty pro vybraný právní akt vyhledaný prostřednictvím jednoduchého vyhledávání. Vrací se vždy všechny nalezené záznamy. Řazení popsáno v poznámce výstupního DTO."""
    query = None
    path = "/jednoducha-vyhledavani/zneni"
    return request_json("esbirka", "POST", path, query=query, body=body)


@_register
def vypis_rozsirene_vyhledavani(body: dict[str, Any] | None = None) -> Any:
    """[e-Sbírka] Řazeno je  implicitně dle relevance nalezených záznamů (fulltext). V případě, že není vyhledáváno dle fulltextu, bude implicitní řazení ještě dodefinováno (nejspíše nějaké pořadi dat záznamů). Klient zašle řazení v podpobě: 'relevance-'."""
    query = None
    path = "/rozsirena-vyhledavani"
    return request_json("esbirka", "POST", path, query=query, body=body)


@_register
def vypis_zneni_a_souvisejici_dokumenty_rozsireneho_vyhledavani(body: dict[str, Any] | None = None) -> Any:
    """[e-Sbírka] Vypíše znění a související dokumenty pro vybraný právní akt vyhledaný prostřednictvím rozšířeného vyhledávání. Vrací se vždy všechny nalezené záznamy. Řazení popsáno v poznámce výstupního DTO."""
    query = None
    path = "/rozsirena-vyhledavani/zneni"
    return request_json("esbirka", "POST", path, query=query, body=body)


@_register
def vypis_nabidku_nazvu_dokumentu_sbirky(cast_nazvu: str | None = None, max_pocet: int | None = None) -> Any:
    """[e-Sbírka] Metoda pro načtení názvů právních aktů jako autocomplete. Uživatel zadá část názvu (nebo i část alternativního názvu) a vrátí se mu prvních (maxPocet) názvů dokumentů sbírky. Bez duplicitních názvu (distinct)."""
    query = {
        "castNazvu": cast_nazvu,
        "maxPocet": max_pocet,
    }
    path = "/rozsirena-vyhledavani/nabidka-nazvu-dokumentu-sbirky"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_nabidku_kodu_dokumentu_sbirky(cast_cisla: str | None = None, max_pocet: int | None = None) -> Any:
    """[e-Sbírka] Metoda pro načtení čísel právních aktů jako autocomplete pro rozšířené vyhledávání. Uživatel zadá část čísla právního aktu (v api položka kodDokumentuSbirky) a vrátí se mu prvních (maxPocet) čísel právních aktů (kodDokumentuSbirky)."""
    query = {
        "castCisla": cast_cisla,
        "maxPocet": max_pocet,
    }
    path = "/rozsirena-vyhledavani/nabidka-kodu-dokumentu-sbirky"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_nabidku_nazvu_konceptu_czech_voc(kod_schematu_konceptu: str, cast_nazvu: str | None = None, max_pocet: int | None = None) -> Any:
    """[e-Sbírka] Vypíše nabídku pro autocomplete názvů pojmů czechvoc z daného rejstříku (schématu). Bez duplicitních názvu (distinct)."""
    query = {
        "castNazvu": cast_nazvu,
        "maxPocet": max_pocet,
    }
    path = f"/rozsirena-vyhledavani/{encode_path_param(kod_schematu_konceptu)}/nabidka-nazvu-konceptu-czechvoc"
    return request_json("esbirka", "GET", path, query=query)


@_register
def vypis_nabidku_kodu_castku(cast_kodu: str | None = None, max_pocet: int | None = None) -> Any:
    """[e-Sbírka] Metoda pro načtení kódů částek jako autocomplete pro rozšířené vyhledávání. Uživatel zadá část kódu částky a vrátí se mu prvních (maxPocet) kódů částek. Kódem částek je myšleno formátované číslo částky včetně roku, tedy např. '65/1961'"""
    query = {
        "castKodu": cast_kodu,
        "maxPocet": max_pocet,
    }
    path = "/rozsirena-vyhledavani/nabidka-kodu-castek"
    return request_json("esbirka", "GET", path, query=query)


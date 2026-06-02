from dataclasses import dataclass
from typing import Any, Mapping

# clas menyimpan data batik
@dataclass
class BatikData:
    nama_motif: str
    ukuran: str
    bahan_kain: str
    jenis_pewarnaan: str
    kualitas: str
    harga: str
    peruntukan: str
    warna_dominan: str
    deskripsi: str
    admin_id: int
    image_url: str | None = None
    deskripsi_preprocessed: str = ""
    shopee_link: str = "https://shopee.co.id/"
    tokopedia_link: str = "https://www.tokopedia.com/"

    @staticmethod
    def _clean(value: Any) -> str:
        if value is None:
            return ""
        return str(value).strip()

    @classmethod
    def from_form(
        cls,
        form: Mapping[str, Any],
        admin_id: int,
        image_url: str | None = None,
        deskripsi_preprocessed: str = ""
    ) -> "BatikData":
        return cls(
            nama_motif=cls._clean(form.get("nama_motif")),
            ukuran=cls._clean(form.get("ukuran")),
            bahan_kain=cls._clean(form.get("bahan_kain")),
            jenis_pewarnaan=cls._clean(form.get("jenis_pewarnaan")),
            kualitas=cls._clean(form.get("kualitas")),
            harga=cls._clean(form.get("harga")),
            peruntukan=cls._clean(form.get("peruntukan")),
            warna_dominan=cls._clean(form.get("warna_dominan")),
            deskripsi=cls._clean(form.get("deskripsi")),
            admin_id=int(admin_id),
            image_url=image_url,
            deskripsi_preprocessed=cls._clean(deskripsi_preprocessed),
            shopee_link=cls._clean(form.get("shopee_link") or "https://shopee.co.id/"),
            tokopedia_link=cls._clean(form.get("tokopedia_link") or "https://www.tokopedia.com/")
        )

    def to_insert_tuple(self) -> tuple[Any, ...]:
        return (
            self.nama_motif,
            self.ukuran,
            self.bahan_kain,
            self.jenis_pewarnaan,
            self.kualitas,
            self.harga,
            self.peruntukan,
            self.warna_dominan,
            self.deskripsi,
            self.image_url,
            self.admin_id,
            self.deskripsi_preprocessed,
            self.shopee_link,
            self.tokopedia_link
        )

    def to_update_tuple(self, batik_id: int, include_image: bool = True) -> tuple[Any, ...]:
        base = (
            self.nama_motif,
            self.ukuran,
            self.deskripsi,
            self.bahan_kain,
            self.jenis_pewarnaan,
            self.kualitas,
            self.peruntukan,
            self.warna_dominan,
            self.harga,
        )

        if include_image:
            return base + (
                self.image_url,
                self.deskripsi_preprocessed,
                self.shopee_link,
                self.tokopedia_link,
                batik_id,
                self.admin_id,
            )

        return base + (
            self.deskripsi_preprocessed,
            self.shopee_link,
            self.tokopedia_link,
            batik_id,
            self.admin_id,
        )

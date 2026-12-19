import sys
import unittest
import datetime as dt
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from mirror_nocturna import find_twenty, find_quesalio, find_notitimbas, find_vivi

DAY=dt.date(2026,12,14)
NUMS=["2010","7859","6771","5268","5076","9023","3550","2876","3806","3153",
      "4881","8056","9611","6830","9068","4573","4014","6856","2997","4598"]

class ParserTest(unittest.TestCase):
    def test_tn_inline(self):
        text="Nacional Nocturna Lunes 14/12/2026 A la cabeza 2010 Leche "
        text+=" ".join(f"{i:02d} {n}" for i,n in enumerate(NUMS,1))
        text+=" Vespertina Lunes 14/12/2026 "+" ".join(f"{i:02d} 9999" for i in range(1,21))
        self.assertEqual(find_twenty(text,DAY),NUMS)

    def test_a_la_cabeza_numbered(self):
        text="Quiniela de la Ciudad Nocturna del 14/12/2026 A la cabeza 2010 Los 20 números Provisorio "
        text+=" ".join(f"{i}. {i} {n}" for i,n in enumerate(NUMS,1))
        self.assertEqual(find_twenty(text,DAY),NUMS)

    def test_wrong_date(self):
        text="Nocturna 13/12/2026 "+" ".join(f"{i} {n}" for i,n in enumerate(NUMS,1))
        self.assertIsNone(find_twenty(text,DAY))

    def test_incomplete(self):
        text="Nocturna 14/12/2026 "+" ".join(f"{i} {n}" for i,n in enumerate(NUMS[:19],1))
        self.assertIsNone(find_twenty(text,DAY))

    def test_must_not_mix_turnos(self):
        text="Nocturna 14/12/2026 "+" ".join(f"{i} {n}" for i,n in enumerate(NUMS[:10],1))
        text+=" Vespertina 14/12/2026 "+" ".join(f"{i} {n}" for i,n in enumerate(NUMS,1))
        self.assertIsNone(find_twenty(text,DAY))


    def test_vivi_json_twenty_positions(self):
        fixture={"error":0,"datos":{
          "3":{f"momento_dato_{i}":"9999" for i in range(1,21)},
          "4":{f"momento_dato_{i}":n for i,n in enumerate(NUMS,1)}
        }}
        self.assertEqual(find_vivi(fixture),NUMS)
        self.assertIsNone(find_vivi({"error":0,"datos":{"4":{"momento_dato_1":"1395"}}}))
        self.assertIsNone(find_vivi({"error":1,"datos":fixture["datos"]}))
        self.assertIsNone(find_vivi({"error":0,"datos":{"1":fixture["datos"]["4"]}}))

    def test_quesalio_interleaved_columns(self):
        # En Qué Salió, cada fila contiene 1º y 11º, 2º y 12º, etc.
        rows=" ".join(
            f"{i} {NUMS[i-1]} {i+10} {NUMS[i+9]}" for i in range(1,11)
        )
        text=("Nocturna · 15 de diciembre de 2026 · 21:00 h "
              "La cabeza fue 4791. Los 20 números Pos. Número Pos. Número "+
              rows+" Cabeza en los sueños: ...")
        self.assertIsNone(find_quesalio(text, DAY))
        self.assertEqual(find_quesalio(text, dt.date(2026,12,15)), NUMS)

    def test_notitimbas_ordinals(self):
        text=("martes 15 de diciembre de 2026 "
              "Sorteo finalizado Quiniela de Nacional (Ciudad)Nocturna "
              "· 21:00 h · martes 15/12 Cabeza · Nocturna 2010 20/20 premios "+
              " ".join(f"{i:02d} {i}º:{n}" for i,n in enumerate(NUMS,1))+
              " Sorteo finalizado Quiniela de Provincia Nocturna")
        self.assertEqual(find_notitimbas(text, dt.date(2026,12,15)), NUMS)
        self.assertIsNone(find_notitimbas(text,DAY))
        self.assertIsNone(find_notitimbas(text.replace("Nacional (Ciudad)","Provincia"),dt.date(2026,12,15)))

if __name__=="__main__":
    unittest.main()

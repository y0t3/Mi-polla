import sys
import unittest
import datetime as dt
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from mirror_nocturna import find_twenty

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

if __name__=="__main__":
    unittest.main()

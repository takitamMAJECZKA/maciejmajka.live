# Modele maciejmajka.live

Z katalogu projektu uruchom w PowerShellu

```powershell
& 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe' -b -P tools/run_mcp.py
node tools/previews.mjs
node tools/check.mjs
```

Skrypt uruchamia lokalną kopię [dodatku Blender MCP](https://github.com/ahujasid/mcp-for-blender) przez `execute_code` bez otwierania portu. Zapisuje modele w `public/models` i podglądy w `renders`. Dopisz `-- auto` lub np. `-- dom praca`, aby ograniczyć eksport. Dodanie `draft` po nazwach scen aktualizuje tylko podglądy.

Opcja `-- auto export-only` pomija renderowanie podglądów. Eksporter osadza mapy materiałów w GLB i kompresuje siatki za pomocą Meshopt. Skrypt `previews.mjs` przycina przezroczyste rendery i generuje pliki WebP dla nawigacji oraz podglądu podczas ładowania. Test ładuje tekstury, sprawdza osobne współrzędne UV twarzy, dekoduje siatki, odtwarza animację i sprawdza widoczność wszystkich wierzchołków w dwóch proporcjach ekranu.

## Astra

Kształt tylnej klapy, lamp i zderzaka w `tailgate.py` powstał na podstawie zdjęcia przekazanego w rozmowie. Na tablicy widnieje nazwa modelu. Poziom detali porównano z [atlasem Nissana Almery](https://zegarek.tech/). Astra jest modelem do oglądania z zewnątrz. Kabina ma wyposażenie widoczne przez szyby. Model nie obejmuje działającego układu napędowego ani otwierania drzwi.

## Postać

Pięć zdjęć Macieja posłużyło do modelowania twarzy, fryzury i strojów. Tekstura skóry powstaje proceduralnie. Zdjęcia nie są potrzebne do odtworzenia modeli. Kształt profilu i sylwetka poniżej pasa są przybliżone.

Plik `wardrobe.py` dopasowuje rękawy i nogawki do pozy stawów. W domu Maciej ma jasny polar, w pracy zielony na białej koszulce, a na szlaku brązową kurtkę i oliwkowy plecak. Do kontroli stroju bez otoczenia użyj `-- dom praca gory outfit`. Opcja zapisuje tylko pliki `renders/look-*.png`. Do oceny twarzy służy `-- gory draft portrait-only`.

`tools/head.json` zawiera wierzchołki i czworokąty głowy z grupy body siatki [MakeHuman hm08](https://github.com/makehumancommunity/makehuman/blob/master/makehuman/data/3dobjs/base.obj). Do współrzędnych dodano przesunięcia z [caucasian-male-young](https://github.com/makehumancommunity/makehuman/blob/master/makehuman/data/targets/macrodetails/caucasian-male-young.target) oraz [universal-male-young-maxmuscle-averageweight](https://github.com/makehumancommunity/makehuman/blob/master/makehuman/data/targets/macrodetails/universal-male-young-maxmuscle-averageweight.target). Zachowano ściany, których wszystkie wierzchołki mają Y większe od 6,48. Wszystkie trzy zasoby są oznaczone CC0. Autorzy wymienieni w plikach to Data Collection AB, Joel Palmius, Jonas Hauquier i Manuel Bastioni.

`tools/arm.json` pochodzi z tej samej siatki CC0 i używa obu wymienionych modyfikatorów. Obejmuje ściany, dla których każdy wierzchołek spełnia warunki X > 2,14, Y > 0,75 i X − 0,85 Y > −2,55. Skrypt `arms.py` odbija siatkę względem osi X i dopasowuje stawy do pozycji postaci w każdej scenie.

## Zdjęcia referencyjne

Fotografie posłużyły do porównania kształtów, kolorów i wyposażenia. Dodatkowo scena sklepu wykorzystuje grafikę produktową i reklamową Żabki. Listę źródeł atlasu zawiera `detail_praca.py`.

- [Astra H 2005, przód i tył](https://qesot.com/cars/en/product/2352/)
- [Strefa kas Żabki](https://www.wiadomoscihandlowe.pl/tylko-w-naszym-portalu/zabka-stawia-na-wspolprace-z-e-commerce-w-sklepach-mozna-odbierac-zakupy-z-zalando-2418592)
- [Żabka Café i ekspres](https://www.wiadomoscihandlowe.pl/najwieksze-sieci-handlowe/zabka/zabka-z-5-tys-sklepow-w-polsce-tylko-u-nas-2452306)
- [Pokój z lamelami, łóżkiem i biurkiem](https://f-projektow.pl/pl/jak-zaprojektowac-funkcjonalny-pokoj-mlodziezowy-7-zasad-z-projektow.htm)
- [Sala z zieloną tablicą](https://wiadomosci.radiozet.pl/polska/nauczyciele-polskiego-porzucaja-swoj-przedmiot-nowy-trend-w-szkolach)
- [Ławka, hantle i stojaki](https://mosir-kamien.pl/cms/2663)
- [Zimowy szlak](https://www.szlaki.net.pl/szlak.php?id=241145)
- [Drogowskazy na Hali Gąsienicowej](https://mapa-turystyczna.pl/photo/10634)
- [Astra H, pięciodrzwiowy hatchback od tyłu](https://commons.wikimedia.org/wiki/File:Opel_Astra_H_F%C3%BCnft%C3%BCrer_Heck.JPG)
- [Ławka treningowa](https://www.roguefitness.com/rogue-westside-bench-2-0) i [talerze](https://www.roguefitness.com/rogue-kg-competition-plates)

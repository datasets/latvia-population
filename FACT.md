# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'E'
import csv
T={int(r['year']):r for r in csv.DictReader(open('data/latvia-population.csv'))}; g=lambda c,y:int(T[y][c]) if T[y][c] else None; S=lambda c:{y:g(c,y) for y in T if g(c,y) is not None}
P=S('population'); print('years',min(T),max(T),'; population 1920-1935',[(y,P[y]) for y in P if y<1946],'1946',P[1946],'1990',P[1990],'2026',P[2026],'; peak',max((n,y) for y,n in P.items()),'; 1990-2026',P[2026]-P[1990],round(100*(P[2026]/P[1990]-1),1),'%; 2026/1925',round(P[2026]/P[1925],4))
print('years with a rise since 1990',[y for y in range(1990,2026) if g('population_change',y)>0],'; years when population was at or below 2026',[y for y in P if y<2026 and P[y]<=P[2026]])
M,N=S('net_migration'),S('natural_change'); s=lambda d,a,b:sum(d[y] for y in range(a,b+1))
print('net migration 1990-2025',s(M,1990,2025),'1946-1988',s(M,1946,1988),'; births minus deaths 1990-2025',s(N,1990,2025),'; years with net arrivals since 1989',[y for y in range(1989,2026) if M[y]>0],M[2022],'; years with net departures 1946-1988',[y for y in range(1946,1989) if M[y]<0],'; largest losses',sorted((n,y) for y,n in M.items())[:3])
B,D=S('births'),S('deaths'); print('births lowest',sorted((n,y) for y,n in B.items())[:3],'highest',sorted(((n,y) for y,n in B.items()),reverse=True)[:3],'; 1997',B[1997],'; births missing',[y for y in T if y not in B],'; deaths missing',[y for y in T if y not in D],'; deaths 2025',D[2025],'per birth',round(D[2025]/B[2025],2)); print('last year with more births than deaths',max(y for y in N if N[y]>0),'; deaths 1936-1943',[D[y] for y in range(1936,1944)])
print('infant deaths per 1,000 births 1920, 2024, 2025',[T[y]['infant_deaths_per_1000_births'] for y in (1920,2024,2025)],'; marriages 1990, 2025',g('marriages',1990),g('marriages',2025),'; divorces',g('divorces',1990),g('divorces',2025))
print('start of 2022 to start of 2023',P[2023]-P[2022],'; published change in 2022',g('population_change',2022)); print('1935 population implied by the birth rate',round(1000*B[1935]/float(T[1935]['births_per_1000'])),'against',P[1935])
print('net migration 1946-1947',s(M,1946,1947),'; marriages and divorces per 1,000 in 1990, 2025',[T[y][c] for c in ('marriages_per_1000','divorces_per_1000') for y in (1990,2025)])
print('population implied by births / birth rate',[(y,round(1000*B[y]/float(T[y]['births_per_1000'])),P[y]) for y in (1925,1930,1935)])
E
```

Printed on 23 December 2026:

```
years 1920 2026 ; population 1920-1935 [(1920, 1596131), (1925, 1844805), (1930, 1900045), (1935, 1905936)] 1946 1553577 1990 2668140 2026 1845096 ; peak (2668140, 1990) ; 1990-2026 -823044 -30.8 %; 2026/1925 1.0002
years with a rise since 1990 [2022] ; years when population was at or below 2026 [1920, 1925, 1946, 1947]
net migration 1990-2025 -455543 1946-1988 762026 ; births minus deaths 1990-2025 -379732 ; years with net arrivals since 1989 [2022] 22028 ; years with net departures 1946-1988 [1949, 1950, 1951, 1958] ; largest losses [(-53474, 1992), (-35640, 2010), (-34477, 2009)]
births lowest [(11931, 2025), (12887, 2024), (14490, 2023)] highest [(42135, 1987), (41960, 1986), (41796, 1923)] ; 1997 18830 ; births missing [1944, 2026] ; deaths missing [1944, 1945, 2026] ; deaths 2025 26109 per birth 2.19
last year with more births than deaths 1990 ; deaths 1936-1943 [27646, 28083, 26703, 27827, 30355, 30434, 29940, 29904]
infant deaths per 1,000 births 1920, 2024, 2025 ['128.4', '1.5', '2.9'] ; marriages 1990, 2025 23619 10457 ; divorces 10783 5111
start of 2022 to start of 2023 19482 ; published change in 2022 7251
1935 population implied by the birth rate 1955625 against 1905936
net migration 1946-1947 302167 ; marriages and divorces per 1,000 in 1990, 2025 ['8.9', '5.6', '4', '2.8']
population implied by births / birth rate [(1925, 1860991, 1844805), (1930, 1910859, 1900045), (1935, 1955625, 1905936)]
```

Not from the data: 94,000 Jews in Latvia in 1935 and their murder under German occupation are from the United States Holocaust Memorial Museum, https://encyclopedia.ushmm.org/content/en/article/latvia (the bureau's own table IRE010 gives 93,370 for the 1935 census on present territory). The transfer of part of the Abrene district is from https://en.wikipedia.org/wiki/Abrene_District . The new counting method, foreign students, census corrections and census dates are from the notes to table IRS010 and its metadata page, https://stat.gov.lv/en/metadata/5911-population-and-key-demographic-indicators . The licence notice on https://stat.gov.lv/en/about-osp sits in a fold-out section: its text is in the page's source, and has to be opened to read in a browser.

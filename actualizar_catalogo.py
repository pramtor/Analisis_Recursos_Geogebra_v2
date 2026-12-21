#!/usr/bin/env python3
"""Actualiza el Catálogo general de GeoGebra.

Compara el listado que ya tienes (CSV con la columna «Enlace») con lo que devuelve ahora la API pública de GeoGebra
para los nueve autores del catálogo y escribe tres archivos junto al CSV:
  novedades.csv   recursos nuevos, ya con bloque, relevancia y nivel orientativos (confianza baja: revísalos)
  retirados.csv   recursos que estaban en tu listado y ya no son públicos o han sido borrados
  cambios.csv     recursos cuyo título ha cambiado

Uso:  python3 actualizar_catalogo.py listado_titulo_a_titulo.csv
Solo usa la biblioteca estándar de Python 3.9+. Necesita acceso a https://api.geogebra.org
"""
import csv,json,re,sys,time,unicodedata,urllib.request,urllib.error,os
USERS={"Daniel Mentrard":129,"Javier Cayetano":633089,"Rafael Losada":380,"Michael Borcherds":94,"Markus Hohenwarter":81,"Instituto GeoGebra de Cantabria":1729383,"Álvaro Fernández y Pablo Triviño":790411,"Tim Brzezinski":1950383,"Manuel Sada":1195}
def norm(s): return unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
RULES=[
("T",r"trig|sinus|\bsine\b|\bcos\b|cosine|cosinus|\bseno\b|\bcoseno|radian|unit circle|cercle trigo|pythag|pitag|theoreme de pythagore|\bsin\(|sin x|sen\("),
("X",r"complex|complejo|imaginar|argand|mandelbrot|julia"),
("C",r"conic|conica|parabol|ellips|hyperbol|hiperbol|directrix|focus|foyer"),
("I",r"integral|riemann|antiderivad|primitiv|area under|area bajo|volume of revolution|volumen de revol|solid of revol|simpson|trapez"),
("D",r"derivad|derivative|tangent line|gradient|tasa de variacion|differenti|derivee|taylor"),
("L",r"limit|continu|asymptot|asintot|sequence|sucesion|serie|convergen"),
("M",r"matri|matrix|vector|determin|eigen|svd|linear transform|lineal|espacio vectorial|recta en el espacio|plano en el espacio|producto escalar|dot product|cross product"),
("P",r"probab|estadist|statist|dice|dado|coin|moneda|binomial|normal distrib|histogram|histograma|regres|media|mediana|moda|varianza|random|aleator|monty|combinat|permut|venn|bayes|tabla de frecuenc|diagrama de caja|box plot|scatter|poll|encuesta"),
("F",r"funcion|function|fonction|grafica|graph|parabola|quadratic|cuadratic|exponencial|exponential|logarit|logarithm|polynomial|polinom|lineal|linear|slope|pendiente|domain|dominio|piecewise|a trozos|transform"),
("A",r"algebra|ecuacion|equation|inecuacion|inequalit|sistema|system of|polinomio|factor|binomio|monomio|expresion|identidad|radical|raiz|fraccion algebraica|despej|solve|resuelve|incognita|formula"),
("R",r"aritmetic|fraccion|fraction|decimal|porcentaj|percent|mcd|mcm|divisib|primo|prime|potencia|power|entero|integer|numero|number|operaciones|suma|resta|multiplic|division|tabla de multiplicar|proporcion|ratio|regla de tres|calculo mental|cuenta|count|moneda|dinero|money|interes"),
("O",r"poliedr|polyhedr|solid|solido|cubo|cube|esfera|sphere|cilindro|cylinder|cono|cone|piramide|pyramid|prisma|prism|3d|surface|superficie|torus|toro|platon|tetrahedron|tetraedro|dodecah|icosah"),
("U",r"curve|curva|spiral|espiral|cicloide|cycloid|cardioid|lissajous|epicycloid|hipocicl|catenar|parametric|parametr|polar|rose|rosa|bezier|spline|lemniscat|envelope|envolvente"),
("S",r"\bart\b|\barte\b|escher|illusion|ilusion|optical|mosaic|mosaico|teselac|tessell|tiling|fractal|kaleido|pattern|patron|origami|logo|dibujo|drawing|paint|music|musica|rangoli|mandala|hex|puzzle|rompecabez|juego|game|cartoon"),
("Y",r"physic|fisica|physique|planet|orbit|astronom|projectile|proyectil|pendulum|pendulo|spring|muelle|wave|onda|circuit|lens|lente|optics|optica|gravity|gravedad|kepler|newton|velocity|velocidad|moment|force|fuerza|energy|energia|gas|temperature|mecanism|mechanism|gear|engranaje|planetari|eclipse|moon|luna|sun|earth|tierra"),
("V",r"proof|demostracion|prueba|visual|without words|sin palabras|preuve|identity|identidad notable|pizza theorem|demonstr"),
("G",r"geometr|triang|circle|circulo|circunfer|polig|polygon|cuadril|quadrilat|rectang|rectangulo|square|cuadrado|rhomb|rombo|paralelogr|trapez|bisect|mediatriz|perpendic|parallel|paralel|simetr|symmetr|rotacion|rotation|traslacion|translation|homotec|similar|semejan|thales|tales|euler|incircle|circumcircle|incentro|circuncentro|baricentro|centroid|ortocentro|locus|lugar geom|area|perimeter|perimetro|angle|angulo|compas|compass|construc|regla|ruler|transformacion|coordenad|coordinate|cartesian|distance|distancia|punto medio|midpoint|apollon|pappus|ceva|menelao|miquel|morley|napoleon|dissect|diseccion"),
]
BLR={"Q":"Alta","N":"Media","H":"Media","J":"Media","E":"Media","T":"Alta","F":"Alta","C":"Alta","I":"Alta","D":"Alta","L":"Alta","V":"Media","G":"Media","A":"Media","P":"Media","M":"Media","X":"Ampliación","Y":"Baja","U":"Baja","O":"Baja","R":"Baja","S":"Baja","W":"Fuera","Z":"Rev","K":"Rev"}
def block(t):
    n=norm(t)
    if re.search(r"curso completo|apuntes|temario|unidad didactica|programacion|taller|conferenc|tarea|ejemplos? de|manual|tutorial|^test|prueba$|^untitled|sin titulo|^geogebra$|^mi |^my |^copia de|^copy of|^worksheet|^activity|^actividad$",n) and not re.search("geometr|funcion",n): return "K"
    for b,rx in RULES:
        if re.search(rx,n): return b
    return "Z"
def levels(t,b):
    n=norm(t);s=set()
    if re.search(r"1\W{0,3}(o|º|eso)?\W*eso|2\W{0,3}(o|º|eso)?\W*eso|\b[12]\W?eso|primaria|grade [5-8]\b|6eme|5eme|cycle 3",n):s.add("E12")
    if re.search(r"\b[34]\W{0,3}(o|º)?\W*eso|3\s*eso|4\s*eso|grade (9|10)\b|3eme|4eme|seconde",n):s.add("E34")
    if re.search(r"1\W{0,3}(o|º)?\W*bach|bach\w*\W*1|1\W?bach|premiere|grade 11\b",n):s.add("B1")
    if re.search(r"2\W{0,3}(o|º)?\W*bach|bach\w*\W*2|2\W?bach|\bpau\b|evau|ebau|selectividad|terminale|grade 12\b|matematicas ii\b",n):s.add("B2")
    if not s:
        d={"T":["E34","B1"],"F":["E34","B1"],"C":["B1"],"I":["B2"],"D":["B2"],"L":["B2"],"M":["B2"],"P":["E34"],"G":["E12"],"A":["E34"],"R":["E12"],"V":["E34"],"X":["B2"],"O":["AM"],"U":["AM"],"S":["AM"],"Y":["AM"],"W":["AM"]}.get(b,[])
        s=set(d)
    if BLR[b] in("Ampliación","Baja","Fuera"): s.add("AM")
    return [x for x in ["E12","E34","B1","B2","AM"] if x in s]

EXTRA=[
("O",r"augmented reality|realidad aumentada|\bdomes?\b|spherical|esferic|volume|volumen"),
("K",r"^animation \d|^animacion \d|^action \d|^accion \d|^quiz\b|^test\b|^challenge|^exercise|^ejercicio|^problem|^demo\b|^undefined|^template|^plantilla|^math|^matematicas\b|^geogebra|^untitled|^sin titulo|temari|matematicasii|evau|ebau|criterios|^nivel|extraordinaria|septiembre"),
("G",r"theorem|teorema|voronoi|\bpoints?\b|\bpuntos?\b|segment|kite|\brecta\b|isometr|dilation|congruen|friso|perspective|\bplanes?\b|\bcross\b|\bline\b|\blines\b|\blinea|knot|figure|figura|shape|forma|trazo|dibuj"),
("R",r"exponent|potencias|multiplo|binaria|numerica|soustraction|nombres|intervalo|sumar|restar|fibonacci|\bprimes?\b"),
("P",r"combinacion|tree diagram|arbol|diagrama de arbol|average|datos|\bdata\b|chance|azar|sorteo|\bluck"),
("D",r"rates? of change|rate\b|rates\b|calculus|calculo|tangent"),
("Y",r"linkage|clock|reloj|movimiento|posicion|cerilla|\bball\b|bottle|\beggs?\b|\blights?\b|farola|motion|trajectory|trayectoria|wheel|rueda|bridge|puente|ship|barco"),
("A",r"expression|expresion|addition of|notacion|\bvariable|ecuac|solving|solucion|polynom"),
("F",r"\bplot|curve fitting|\bmodel|\bmodelo|linear model|trend|tendencia"),
]
PRE=[
("J",r"programacion lineal|linear programming|inecuacion|inequalit|region factible|feasible region|simplex|desigualdad"),
("E",r"distribucion normal|normal distribution|binomial (distribution|law|probab)|ley binomial|bell curve|campana de gauss|intervalo de confianza|confidence interval|muestreo|sampling|inferencia|hypothesis|contraste de hipotesis|central limit|teorema central|z-?score|regresion|regression|correlacion|correlation|scatter ?plot|diagrama de dispersion|nube de puntos|variable aleatoria|random variable|poisson|esperanza|expected value|probability distribution|distribucion de probabilidad"),
("H",r"combinat|combinacion|permutacion|permutations?\b|variaciones y|binomio de newton|binomial (theorem|expansion)|pascal'?s? triangle|triangulo de pascal|counting principle|principio de multiplicacion"),
("N",r"sucesion|progresion|progression|number sequence|arithmetic sequence|geometric sequence|sucesion de fibonacci|fibonacci sequence|sequences? and series"),
("Q",r"proporcion|proportion|porcentaj|percent|regla de tres|descuent|discount|interes (simple|compuesto)|compound interest|simple interest|interest rate|financ|prestamo|loan|hipoteca|mortgage|\biva\b|impuesto|\btax\b|reparto"),
("K",r"^(\d.{0,3})?(eso|bach\w*)\W.*matematicas|matematicas\W*(\d|academ|aplicad)|competencias matematicas|menu de|indice|presentacion|portada"),
("W",r"divergence|\bcurl\b|differential equation|ecuacion(es)? diferencial|vector ?field|campo vectorial|multivariable|f\(x,? ?y\)|partial deriv|derivada parcial|laplace|fourier|double integral|integral doble|gradient field|cuadrica|quadric|jacobian|hessian"),
("L",r"sandwich|squeeze|series of|serie de|sucesion|sequence|convergen"),
("V",r"\(a ?[+-] ?b\)|factori[sz]ation|without word|sin palabras|visual proof|proof w|notable"),
("P",r"chart|\bpie\b|radar|bar graph|grafico de barras|grafico circular|diagrama de sectores|pictogram"),
("X",r"complej|imaginar"),
("A",r"polinomi|fracciones algebraicas|ecuaciones|inecuaciones|sistemas de"),
("G",r"transformaciones en el plano|movimientos y transformaciones|movimientos en el plano|teselac|mosaico"),
("F",r"log\(|logaritm|exponencial"),
]
def block2(t):
    n=norm(t)
    for bb,rx in PRE:
        if re.search(rx,n): return bb
    b=block(t)
    if b not in("Z",): return b
    for bb,rx in EXTRA:
        if re.search(rx,n): return bb
    return "Z"
def levels2(t,b,inherit=None):
    n=norm(t)
    if not re.search(r"eso|bach|pau|evau|ebau|grade|primaria|seconde|premiere|terminale|\d.?(o|º)\b",n) and inherit: return inherit
    return levels(t,b)
def explicit_levels(t):
    n=norm(t)
    return bool(re.search(r"\beso\b|\d\W{0,2}eso|bach|\bpau\b|evau|ebau|grade \d|primaria|seconde|premiere|terminale|matematicas ii\b",n))

BLN={"T":"Trigonometría","F":"Funciones","C":"Cónicas","I":"Integrales y volúmenes","D":"Derivadas","L":"Límites y continuidad","V":"Demostraciones visuales","G":"Geometría","A":"Álgebra y ecuaciones","P":"Probabilidad y estadística","M":"Matrices y vectores","X":"Números complejos","Y":"Física y astronomía","U":"Curvas especiales","O":"Poliedros y superficies","R":"Aritmética","S":"Arte e ilusiones","W":"Cálculo avanzado","Z":"Otros sin clasificar","K":"Curso completo y varios","Q":"Proporcionalidad y finanzas","N":"Sucesiones y progresiones","H":"Combinatoria","J":"Programación lineal e inecuaciones","E":"Distribuciones, inferencia y regresión"}
LVN={"E12":"1.º–2.º ESO","E34":"3.º–4.º ESO","B1":"1.º Bachillerato","B2":"2.º Bachillerato / PAU","AM":"Ampliación"}
def get(url,tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"catalogo-geogebra/1.0"}),timeout=30) as r: return json.load(r)
        except (urllib.error.URLError,TimeoutError,json.JSONDecodeError) as e:
            if i==tries-1: raise
            time.sleep(2*(i+1))
def lista(uid):
    out=[];off=0
    while True:
        a=get(f"https://api.geogebra.org/v1.0/users/{uid}/materials?limit=100&offset={off}")
        if not a: break
        out+=a
        if len(a)<100: break
        off+=100
    return out
def idde(url):
    m=re.search(r"geogebra\.org/(?:m/)?([A-Za-z0-9/_.+-]+)$",url.strip());return m.group(1) if m else ""
def limpia(t): return re.sub(r"\s+"," ",t or "").strip() or "(sin título)"
def sani(t): return limpia(t).replace("|","/").replace("`","'").replace("\\","/").replace("${","$ {")  # así se guardaron los títulos del catálogo
def main(path):
    base={}
    with open(path,encoding="utf-8-sig",newline="") as f:
        for r in csv.DictReader(f):
            i=idde(r.get("Enlace",""))
            if i: base[i]={"autor":r.get("Autor",""),"titulo":r.get("Título","")}
    if not base: sys.exit("No encuentro enlaces en la columna «Enlace» de "+path)
    print(f"Listado base: {len(base)} recursos")
    ahora={}
    for autor,uid in USERS.items():
        l=lista(uid);print(f"  {autor}: {len(l)} recursos públicos")
        for x in l:
            if str(x.get("deleted","False")).lower()=="true" or x.get("visibility")!="O": continue
            ahora[str(x["id"])]={"autor":autor,"titulo":limpia(x.get("title")),"tipo":"Libro" if x.get("type")=="book" else "Actividad","fecha":int(x.get("date_created") or 0)}
    nuevos=[i for i in ahora if i not in base]
    retirados=[i for i in base if i not in ahora]
    cambios=[i for i in ahora if i in base and sani(base[i]["titulo"])!=sani(ahora[i]["titulo"])]
    d=os.path.dirname(os.path.abspath(path))
    with open(os.path.join(d,"novedades.csv"),"w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(["Autor","Título","Tipo","Año","Bloque","Nivel orientativo","Confianza","Enlace"])
        for i in sorted(nuevos,key=lambda k:-ahora[k]["fecha"]):
            x=ahora[i];b=block2(x["titulo"]);lv=levels(x["titulo"],b)
            w.writerow([x["autor"],x["titulo"],x["tipo"],time.gmtime(x["fecha"]).tm_year,BLN[b],", ".join(LVN[l] for l in lv),"Baja",f"https://www.geogebra.org/m/{i}"])
    with open(os.path.join(d,"retirados.csv"),"w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(["Autor","Título","Enlace"])
        for i in retirados: w.writerow([base[i]["autor"],base[i]["titulo"],f"https://www.geogebra.org/m/{i}"])
    with open(os.path.join(d,"cambios.csv"),"w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(["Autor","Título anterior","Título nuevo","Enlace"])
        for i in cambios: w.writerow([ahora[i]["autor"],base[i]["titulo"],ahora[i]["titulo"],f"https://www.geogebra.org/m/{i}"])
    print(f"\nNuevos: {len(nuevos)} · Retirados o no públicos: {len(retirados)} · Con título cambiado: {len(cambios)}")
    print("Archivos escritos en",d)
if __name__=="__main__":
    if len(sys.argv)!=2: sys.exit(__doc__)
    main(sys.argv[1])

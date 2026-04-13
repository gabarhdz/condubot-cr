"""Knowledge base with driving education content for Costa Rica."""

KNOWLEDGE_BASE = {
    "señales": [
        {
            "patterns": [
                "que significa alto",
                "que es la señal de pare",
                "cuando debo detenerme",
                "que hago en un alto",
            ],
            "answer": (
                "La señal de alto o pare indica que debes detener completamente "
                "el vehículo, incluso si no vienen otros carros, y continuar "
                "solo cuando sea seguro."
            ),
        },
        {
            "patterns": [
                "que es ceda el paso",
                "cuando uso ceda",
                "como funciona ceder el paso",
                "que significa ceda",
            ],
            "answer": (
                "La señal de ceda el paso indica que debes reducir la velocidad "
                "y permitir el paso a otros vehículos que tienen prioridad antes "
                "de continuar."
            ),
        },
    ],
    "prioridad": [
        {
            "patterns": [
                "quien tiene prioridad en rotonda",
                "como funciona una rotonda",
                "quien pasa primero en rotonda",
                "reglas de rotonda",
            ],
            "answer": (
                "En una rotonda, los vehículos que ya están dentro tienen "
                "prioridad. Debes esperar tu turno antes de ingresar."
            ),
        },
        {
            "patterns": [
                "prioridad peatones",
                "quien pasa primero peatones o carros",
                "reglas paso peatonal",
                "peatones tienen prioridad",
            ],
            "answer": (
                "Los peatones siempre tienen prioridad en pasos peatonales. Debes "
                "detenerte completamente para permitirles cruzar con seguridad."
            ),
        },
    ],
    "normas": [
        {
            "patterns": [
                "puedo usar celular manejando",
                "uso del celular conduciendo",
                "es permitido usar telefono",
                "multa por celular",
            ],
            "answer": (
                "No está permitido usar el celular mientras conduces. Esto puede "
                "causar accidentes y conlleva multas según la ley de tránsito en "
                "Costa Rica."
            ),
        },
        {
            "patterns": [
                "uso del cinturon",
                "es obligatorio el cinturon",
                "porque usar cinturon",
                "regla del cinturon",
            ],
            "answer": (
                "El uso del cinturón de seguridad es obligatorio para todos los "
                "ocupantes del vehículo. Reduce significativamente el riesgo de "
                "lesiones en caso de accidente."
            ),
        },
    ],
    "velocidad": [
        {
            "patterns": [
                "limite de velocidad ciudad",
                "velocidad en zona urbana",
                "cuanto es el limite en ciudad",
                "velocidad maxima urbana",
            ],
            "answer": (
                "En zonas urbanas, el límite de velocidad generalmente es de 40 "
                "a 60 km/h, dependiendo de la señalización."
            ),
        },
        {
            "patterns": [
                "velocidad en carretera",
                "limite en autopista",
                "velocidad maxima carretera",
                "cuanto puedo ir en autopista",
            ],
            "answer": (
                "En carreteras y autopistas, el límite de velocidad suele ser "
                "entre 80 y 100 km/h, según lo indique la señalización."
            ),
        },
    ],
    "defensiva": [
        {
            "patterns": [
                "que es conduccion defensiva",
                "como manejar seguro",
                "manejo preventivo",
                "evitar accidentes",
            ],
            "answer": (
                "La conducción defensiva consiste en anticiparse a posibles "
                "peligros, mantener distancia, respetar normas y estar siempre "
                "atento para evitar accidentes."
            ),
        },
        {
            "patterns": [
                "distancia entre carros",
                "cuanta distancia debo mantener",
                "regla de distancia",
                "espacio entre vehiculos",
            ],
            "answer": (
                "Debes mantener una distancia segura con el vehículo de adelante, "
                "al menos de 2 a 3 segundos, para tener tiempo de reaccionar ante "
                "cualquier imprevisto."
            ),
        },
    ],
    "seguridad": [
        {
            "patterns": [
                "seguridad vial que es",
                "como conducir seguro",
                "reglas de seguridad vial",
                "importancia seguridad vial",
            ],
            "answer": (
                "La seguridad vial busca prevenir accidentes mediante el respeto "
                "de normas, uso de cinturón, atención al entorno y conducción "
                "responsable."
            ),
        },
        {
            "patterns": [
                "conducir bajo alcohol",
                "puedo manejar tomado",
                "alcohol y manejo",
                "multa alcohol",
            ],
            "answer": (
                "Conducir bajo los efectos del alcohol es ilegal y muy peligroso. "
                "Disminuye reflejos y aumenta el riesgo de accidentes graves."
            ),
        },
    ],
}

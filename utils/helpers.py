def obtener_formatos_validos(material):
    """Define qué formas existen para cada material"""
    
    # Regla: Aislamientos rígidos no suelen venir en rollo
    if material in ["Baquelita", "Celerón", "Fibra de Vidrio (G10)"]:
        return ["Plancha / Lámina", "Barra Redonda", "Bocina (Tubo)"]
    
    # Regla: Elastómeros (Cauchos)
    if material in ["Neopreno", "Nitrilo (Buna-N)", "SBR", "Silicona"]:
        return ["Plancha / Lámina", "Rollo / Tela", "Cordón / O-Ring"]

    # Por defecto (Plásticos estándar: Nylon, Teflón, etc.)
    return [
        "Barra Redonda",
        "Barra Cuadrada",
        "Plancha / Lámina",
        "Bocina (Tubo Mecánico)",
        "Rollo / Film"
    ]
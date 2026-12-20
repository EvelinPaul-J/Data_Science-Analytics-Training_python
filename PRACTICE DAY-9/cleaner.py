def clean_cities(names):
    return [name.strip().title() for name in names if name.strip()]
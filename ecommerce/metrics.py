from collections import Counter

def calculate_metrics(valid_events: list[dict]) -> dict:
    """
    Calcula métricas de negocio a partir de eventos ya validados.
    """
    total_revenue = 0.0
    purchases = 0

    users_who_purchased = set()
    users_who_viewed = set()
    product_view_counter = Counter()

    for event in valid_events:
        event_type = event["event_type"]
        user_id = event["user_id"]
        product_id = event.get("product_id")

        if event_type == "purchase":
            total_revenue += event.get("price", 0)
            purchases += 1
            users_who_purchased.add(user_id)

        if event_type == "product_view":
            users_who_viewed.add(user_id)
            if product_id:
                product_view_counter[product_id] += 1

    unique_users = len(
        {e["user_id"] for e in valid_events}
    )

    # Tasa de conversión: compradores / usuarios que vieron al menos un producto
    if users_who_viewed:
        conversion_rate = len(users_who_purchased) / len(users_who_viewed)
    else:
        conversion_rate = 0.0

    # Top productos por vistas (de mayor a menor)
    top_products = [
        {"product_id": pid, "views": count}
        for pid, count in product_view_counter.most_common()
    ]

    return {
        "total_revenue": round(total_revenue, 2),
        "purchases": purchases,
        "unique_users": unique_users,
        "conversion_rate": round(conversion_rate, 4),
        "top_products": top_products,
    }

# Самостоятельная работа

# [x] Вывести все индикаторы на экран.
# [x] Вывести общее количество индикаторов.
# [x] Вывести только IP-адреса.
# [x] Вывести только индикаторы с рейтингом critical.
# [x] Вывести только активные индикаторы.
# [ ] Посчитать количество индикаторов каждого типа.
# [ ] Создать отдельный список активных индикаторов с рейтингом critical.


indicators = [
    {
        "value": "203.0.113.10",
        "type": "ip",
        "rating": "critical",
        "active": True
    },
    {
        "value": "example.org",
        "type": "dns",
        "rating": "high",
        "active": True
    },
    {
        "value": "198.51.100.20",
        "type": "ip",
        "rating": "medium",
        "active": False
    },
    {
        "value": "example.net",
        "type": "dns",
        "rating": "critical",
        "active": True
    }
]
# Вывести все индикаторы на экран.
print(indicators)

# Общее количество индикаторов
print("Total IOCs: ", len(indicators))
ip_indicators = []
critical_indicators = []
active_indicators = []
active_critical_indicators = []
statistics = {}

for ioc in indicators:
    ioc_value = ioc.get("value")
    ioc_type = ioc.get("type")
    ioc_rating = ioc.get("rating")
    is_active = ioc.get("active")

    statistics[ioc_type] = statistics.get(ioc_type, 0) + 1
    
    if ioc_type == 'ip':
        ip_indicators.append(ioc_value) 
    if ioc_rating == 'critical':
        critical_indicators.append(ioc_value)
    if is_active:
        active_indicators.append(ioc_value)
    if ioc_rating == 'critical' and is_active:
        active_critical_indicators.append(ioc_value)

print(f"IOC IP: {ip_indicators}")
print(f"Criticals: {critical_indicators}")
print(f"Active IOC: {active_indicators}")
print(f"Active Criticals {active_critical_indicators}")
print(f"IOC Types: {statistics}")
        


   
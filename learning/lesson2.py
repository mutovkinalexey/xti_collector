# [x] count_indicators(indicators)	Число IOC
# [ ] filter_by_type(indicators, ioc_type)	Список словарей
# [ ] filter_by_rating(indicators, rating)	Список словарей
# [ ] get_active_indicators(indicators)	Список словарей
# [ ] count_by_type(indicators)	Словарь статистики
# [ ] get_active_critical_indicators(indicators)	Список словарей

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

def check_rating(ioc, rating):
    return ioc.get("rating") == rating

def count_indicators(indicators: list[dict]) -> int:
    return len(indicators)

def filter_by_type(indicators: list[dict], type):
     ioc_by_type = []
     for ioc in indicators:
         if ioc.get("type") == type:
             ioc_by_type.append(ioc)
     return ioc_by_type

def filter_by_rating(indicators: list[dict], rating):
     ioc_by_rating = []
     for ioc in indicators:
         if ioc.get("rating") == rating:
             ioc_by_rating.append(ioc)
     return ioc_by_rating

def get_active_indicators(indicators):
    ioc_active = []
    for ioc in indicators:
        if ioc.get("active"):
            ioc_active.append(ioc)
    return ioc_active

def count_by_type(indicators):
    statistics = {}
    for ioc in indicators:
        ioc_type = ioc.get("type")
        statistics[ioc_type] = statistics.get(ioc_type, 0) + 1
    return statistics

def get_active_critical_indicators(indicators):
    active_critical_ioc = []
    for ioc in indicators:
        if ioc.get("rating") == 'critical' and ioc.get("active"):
            active_critical_ioc.append(ioc)
    return active_critical_ioc

ioc = filter_by_type(indicators, 'dns')
print(ioc)
ioc = filter_by_rating(indicators,'high')
print(ioc)
ioc = get_active_indicators(indicators)
print(ioc)
ioc = get_active_critical_indicators(indicators)
print(ioc)

print(count_by_type(indicators))
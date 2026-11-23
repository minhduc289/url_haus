from load_data import load_file
def count_frequency(items): 
    counts = {}
    for item in items: 
        counts[item] = counts.get(item, 0) + 1 
    return counts

def most_frequent(count_obj: dict,n):
    # this functions return the n frequent items
    ordered_count = sorted(count_obj.items(), key = lambda item: item[1], reverse = True)
    top_frequent = ordered_count[:n]
    return top_frequent    

def generate_local_report(records):
    status_counts = count_frequency(record.url_status for record in records)
    scheme_counts = count_frequency(record.scheme for record in records)
    hostname_counts = count_frequency(record.hostname for record in records)
    reporter_counts = count_frequency(record.reporter for record in records)
    threat_counts = count_frequency(record.threat for record in records)
    all_tags= []
    for record in records:  
        tags = record.tags # there are some tags is None ==> None type object is not iterable
        if tags : 
            for tag in tags: 
                all_tags.append(tag)        
    tag_counts = count_frequency(all_tags)
        
    return {"total": len(records),
            "status_counts": most_frequent(status_counts,2),
            "threat_counts": most_frequent(threat_counts,2),
            "scheme_counts": most_frequent(scheme_counts,2), 
            "hostname_counts": most_frequent(hostname_counts,2), 
            "reporter_counts": most_frequent(reporter_counts,2), 
            "tag_counts": most_frequent(tag_counts,2)}
#When I add count_frequency in insde the most_frequent function, it results in what if I don't need count frequency. 


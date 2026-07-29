from statistics import mean


def average(values):

    if not values:

        return 0

    return round(mean(values),2)


def percentage(part,total):

    if total==0:

        return 0

    return round((part/total)*100,2)
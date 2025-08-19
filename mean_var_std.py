import numpy as np

def calculate(lista):
    if len(lista) != 9:
        raise ValueError("List must contain nine numbers.")
    lista = np.array(lista) #transforma a lista já existente em uma lista (array) do tipo numpy, salvando como variável "lista"
    lista = lista.reshape(3, 3)
    print(lista)
    mean_colunms = np.mean(lista, axis=0)
    print(mean_colunms)
    mean_rows = np.mean(lista, axis=1)
    print(mean_rows)
    mean = np.mean(lista)
    print(mean)
    variance_colunms = np.var(lista, axis=0)
    print(variance_colunms)
    variance_rows = np.var(lista, axis=1)
    print(variance_rows)
    variance = np.var(lista)
    print(variance)
    std_colunms = np.std(lista, axis=0)
    print(std_colunms)
    std_rows = np.std(lista, axis=1)
    print(std_rows)
    standard_deviation = np.std(lista)
    print(standard_deviation)
    max_colunms = np.max(lista, axis=0)
    print(max_colunms)
    max_rows = np.max(lista, axis=1)
    print(max_rows)
    max_value = np.max(lista)
    print(max_value)
    min_colunms = np.min(lista, axis=0)
    print(min_colunms)
    min_rows = np.min(lista, axis=1)
    print(min_rows)
    min_value = np.min(lista)
    print(min_value)
    sum_colunms = np.sum(lista, axis=0)
    print(sum_colunms)
    sum_rows = np.sum(lista, axis=1)
    print(sum_rows)
    sum_value = np.sum(lista)
    print(sum_value)
    calculations = {  'mean': [mean_colunms.tolist(), mean_rows.tolist(), mean],
  'variance': [variance_colunms.tolist(), variance_rows.tolist(), variance],
  'standard deviation': [std_colunms.tolist(), std_rows.tolist(), standard_deviation],
  'max': [max_colunms.tolist(), max_rows.tolist(), max_value],
  'min': [min_colunms.tolist(), min_rows.tolist(), min_value],
  'sum': [sum_colunms.tolist(), sum_rows.tolist(), sum_value]}

    return calculations
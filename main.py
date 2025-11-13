from operator import itemgetter

def leggi_glucometers(nome_file):
    with open(nome_file, 'r', encoding='utf-8') as f:

        lista_pazienti = []
        for line in f:
            campi = line.rstrip().split()
            if int(campi[2]) >= 200:
                trovato = False
                for paziente in lista_pazienti:
                    if paziente['ID'] == campi[0]:
                        # trovato paziente
                        trovato = True
                        paziente["ListaOra"].append(campi[1])
                        paziente["ListaGlicemia"].append(int(campi[2]))
                        paziente["count"] += 1

                if not trovato:
                    paziente = {'ID': campi[0],
                                'ListaOra': [],
                                'ListaGlicemia': [],
                                'count': 0}

                    paziente['ListaOra'].append(campi[1])
                    paziente['ListaGlicemia'].append(campi[2])
                    paziente['count'] += 1

                    lista_pazienti.append(paziente)

    # print(lista_pazienti)
    return lista_pazienti


def stampa(l_pazienti):
    for x in sorted(l_pazienti, key=itemgetter('count'), reverse=True):
        print(x['ID'])
        for i in range(0, x['count']):
            print(f"{x['ListaOra'][i]:>5} {x['ListaGlicemia'][i]:>5}")


def main():
    lista_pazienti = leggi_glucometers('glucometers.txt')
    stampa(lista_pazienti)


main()

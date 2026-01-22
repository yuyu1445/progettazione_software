"""
=============================================================================
GENERAZIONE DIAGRAMMA CLASSI UML2 - Sistema Prenotazione Veicoli CarRent
=============================================================================
Questo script genera il diagramma delle classi UML2 per il sistema di
prenotazione veicoli, dimostrando:

PRINCIPI OOP UTILIZZATI:
1. EREDITARIETÀ: Veicolo (classe astratta) -> Auto, Furgone
2. INCAPSULAMENTO: Attributi privati con getter/setter
3. POLIMORFISMO: Metodo calcolaTariffa() sovrascritto nelle sottoclassi
4. ASTRAZIONE: Classe astratta Veicolo con metodo astratto

CLASSI PER PERSISTENZA:
- PrenotazioneRepository: gestisce CRUD prenotazioni sul database
- VeicoloRepository: gestisce CRUD veicoli sul database

Requisiti: pip install graphviz
=============================================================================
"""

import os
os.environ["PATH"] += os.pathsep + r"C:\Program Files\Graphviz\bin"

from graphviz import Digraph


def genera_diagramma_classi():
    """Genera il diagramma delle classi UML2"""

    dot = Digraph(comment='UML Class Diagram - CarRent')
    dot.attr(rankdir='TB', splines='polyline', nodesep='0.8', ranksep='1.0')
    dot.attr('node', fontname='Arial', fontsize='10', shape='record')
    dot.attr('edge', fontname='Arial', fontsize='9')

    # Titolo
    dot.attr(label='Diagramma delle Classi UML2\\nSistema Prenotazione Veicoli - CarRent S.p.A.',
             labelloc='t', fontsize='14', fontname='Arial Bold')

    # =========================================================================
    # CLASSE ASTRATTA VEICOLO (dimostra ASTRAZIONE ed EREDITARIETÀ)
    # =========================================================================
    dot.node('Veicolo', r'{{\<\<abstract\>\>\nVeicolo|'
             r'- _id: int\l'
             r'- _targa: str\l'
             r'- _marca: str\l'
             r'- _modello: str\l'
             r'- _anno: int\l'
             r'- _tariffa_giornaliera: float\l'
             r'- _disponibile: bool\l|'
             r'+ getId(): int\l'
             r'+ getTarga(): str\l'
             r'+ setDisponibile(stato: bool): void\l'
             r'+ isDisponibile(): bool\l'
             r'+ calcolaTariffa(giorni: int): float\l'
             r'+ getTipoVeicolo(): str\l}}',
             style='filled', fillcolor='#FFECB3', color='#FF8F00')

    # =========================================================================
    # CLASSE AUTO (estende Veicolo - EREDITARIETÀ)
    # =========================================================================
    dot.node('Auto', r'{{Auto|'
             r'- _num_posti: int\l'
             r'- _categoria: str\l'
             r'- _aria_condizionata: bool\l|'
             r'+ getNumPosti(): int\l'
             r'+ getCategoria(): str\l'
             r'+ calcolaTariffa(giorni: int): float\l'
             r'+ getTipoVeicolo(): str\l}}',
             style='filled', fillcolor='#C8E6C9', color='#388E3C')

    # =========================================================================
    # CLASSE FURGONE (estende Veicolo - EREDITARIETÀ)
    # =========================================================================
    dot.node('Furgone', r'{{Furgone|'
             r'- _capacita_carico: float\l'
             r'- _altezza_vano: float\l'
             r'- _patente_richiesta: str\l|'
             r'+ getCapacitaCarico(): float\l'
             r'+ getPatenteRichiesta(): str\l'
             r'+ calcolaTariffa(giorni: int): float\l'
             r'+ getTipoVeicolo(): str\l}}',
             style='filled', fillcolor='#C8E6C9', color='#388E3C')

    # =========================================================================
    # CLASSE CLIENTE
    # =========================================================================
    dot.node('Cliente', r'{{Cliente|'
             r'- _id: int\l'
             r'- _nome: str\l'
             r'- _cognome: str\l'
             r'- _email: str\l'
             r'- _telefono: str\l'
             r'- _codice_fiscale: str\l'
             r'- _patente: str\l|'
             r'+ getId(): int\l'
             r'+ getNomeCompleto(): str\l'
             r'+ getEmail(): str\l'
             r'+ setEmail(email: str): void\l'
             r'+ validaPatente(): bool\l}}',
             style='filled', fillcolor='#BBDEFB', color='#1976D2')

    # =========================================================================
    # CLASSE PRENOTAZIONE
    # =========================================================================
    dot.node('Prenotazione', r'{{Prenotazione|'
             r'- _id: int\l'
             r'- _codice_univoco: str\l'
             r'- _data_inizio: date\l'
             r'- _data_fine: date\l'
             r'- _data_creazione: datetime\l'
             r'- _stato: StatoPrenotazione\l'
             r'- _importo_totale: float\l'
             r'- _cliente: Cliente\l'
             r'- _veicolo: Veicolo\l|'
             r'+ getId(): int\l'
             r'+ getCodiceUnivoco(): str\l'
             r'+ calcolaGiorniNoleggio(): int\l'
             r'+ calcolaImportoTotale(): float\l'
             r'+ conferma(): void\l'
             r'+ annulla(): void\l'
             r'+ getStato(): StatoPrenotazione\l}}',
             style='filled', fillcolor='#E1BEE7', color='#7B1FA2')

    # =========================================================================
    # ENUM STATO PRENOTAZIONE
    # =========================================================================
    dot.node('StatoPrenotazione', r'{{\<\<enumeration\>\>\nStatoPrenotazione|'
             r'PENDING\l'
             r'CONFIRMED\l'
             r'CANCELLED\l'
             r'COMPLETED\l'
             r'IN_PROGRESS\l}}',
             style='filled', fillcolor='#FFF9C4', color='#FBC02D')

    # =========================================================================
    # CLASSE PAGAMENTO
    # =========================================================================
    dot.node('Pagamento', r'{{Pagamento|'
             r'- _id: int\l'
             r'- _importo: float\l'
             r'- _data_pagamento: datetime\l'
             r'- _metodo: str\l'
             r'- _stato: str\l'
             r'- _transaction_id: str\l|'
             r'+ getId(): int\l'
             r'+ getImporto(): float\l'
             r'+ elaboraPagamento(): bool\l'
             r'+ getStatoPagamento(): str\l'
             r'+ generaRicevuta(): str\l}}',
             style='filled', fillcolor='#FFCDD2', color='#D32F2F')

    # =========================================================================
    # CLASSE REPOSITORY PRENOTAZIONE (PERSISTENZA DATABASE)
    # =========================================================================
    dot.node('PrenotazioneRepository', r'{{\<\<repository\>\>\nPrenotazioneRepository|'
             r'- _db_session: Session\l|'
             r'+ salva(prenotazione: Prenotazione): int\l'
             r'+ trova_per_id(id: int): Prenotazione\l'
             r'+ trova_per_codice(codice: str): Prenotazione\l'
             r'+ trova_per_cliente(cliente_id: int): List\l'
             r'+ aggiorna(prenotazione: Prenotazione): bool\l'
             r'+ elimina(id: int): bool\l'
             r'+ trova_per_periodo(inizio: date, fine: date): List\l}}',
             style='filled', fillcolor='#B3E5FC', color='#0277BD')

    # =========================================================================
    # CLASSE REPOSITORY VEICOLO (PERSISTENZA DATABASE)
    # =========================================================================
    dot.node('VeicoloRepository', r'{{\<\<repository\>\>\nVeicoloRepository|'
             r'- _db_session: Session\l|'
             r'+ salva(veicolo: Veicolo): int\l'
             r'+ trova_per_id(id: int): Veicolo\l'
             r'+ trova_per_targa(targa: str): Veicolo\l'
             r'+ trova_disponibili(inizio: date, fine: date): List\l'
             r'+ aggiorna_disponibilita(id: int, stato: bool): bool\l'
             r'+ trova_per_categoria(categoria: str): List\l}}',
             style='filled', fillcolor='#B3E5FC', color='#0277BD')

    # =========================================================================
    # CLASSE SERVIZIO PRENOTAZIONE
    # =========================================================================
    dot.node('PrenotazioneService', r'{{\<\<service\>\>\nPrenotazioneService|'
             r'- _prenotazione_repo: PrenotazioneRepository\l'
             r'- _veicolo_repo: VeicoloRepository\l|'
             r'+ creaPrenotazione(...): Prenotazione\l'
             r'+ verificaDisponibilita(veicolo_id: int, ...): bool\l'
             r'+ calcolaPreventivo(veicolo: Veicolo, giorni: int): float\l'
             r'+ confermaPrenotazione(prenotazione_id: int): bool\l'
             r'+ annullaPrenotazione(prenotazione_id: int): bool\l}}',
             style='filled', fillcolor='#D1C4E9', color='#512DA8')

    # =========================================================================
    # RELAZIONI UML
    # =========================================================================

    # EREDITARIETÀ (Generalizzazione): Auto e Furgone estendono Veicolo
    dot.edge('Auto', 'Veicolo', arrowhead='onormal', style='solid', label='extends')
    dot.edge('Furgone', 'Veicolo', arrowhead='onormal', style='solid', label='extends')

    # ASSOCIAZIONE: Prenotazione ha un Cliente (1 a 1)
    dot.edge('Prenotazione', 'Cliente', arrowhead='none',
             headlabel='1', taillabel='0..*', label='  effettua  ')

    # ASSOCIAZIONE: Prenotazione ha un Veicolo (1 a 1)
    dot.edge('Prenotazione', 'Veicolo', arrowhead='none',
             headlabel='1', taillabel='0..*', label='  riguarda  ')

    # ASSOCIAZIONE: Prenotazione ha uno StatoPrenotazione
    dot.edge('Prenotazione', 'StatoPrenotazione', arrowhead='vee', style='dashed',
             label='  usa  ')

    # ASSOCIAZIONE: Prenotazione - Pagamento (1 a 1)
    dot.edge('Prenotazione', 'Pagamento', arrowhead='none',
             headlabel='1', taillabel='1', label='  include  ')

    # DIPENDENZA: Repository gestisce Prenotazione
    dot.edge('PrenotazioneRepository', 'Prenotazione', arrowhead='vee', style='dashed',
             label='  gestisce  ')

    # DIPENDENZA: Repository gestisce Veicolo
    dot.edge('VeicoloRepository', 'Veicolo', arrowhead='vee', style='dashed',
             label='  gestisce  ')

    # DIPENDENZA: Service usa Repository
    dot.edge('PrenotazioneService', 'PrenotazioneRepository', arrowhead='vee', style='dashed',
             label='  usa  ')
    dot.edge('PrenotazioneService', 'VeicoloRepository', arrowhead='vee', style='dashed',
             label='  usa  ')

    # Salvataggio
    dot.render('diagramma_classi_uml', format='png', cleanup=True)
    print("Diagramma classi UML generato: diagramma_classi_uml.png")


if __name__ == '__main__':
    genera_diagramma_classi()

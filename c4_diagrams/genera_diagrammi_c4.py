"""
=============================================================================
GENERAZIONE DIAGRAMMI C4 - Sistema Prenotazione Veicoli CarRent S.p.A.
=============================================================================
Questo script genera i tre livelli di diagrammi C4:
1. System Context - Vista ad alto livello del sistema e attori esterni
2. Container - Applicazioni e servizi che compongono il sistema
3. Component - Componenti interni del container principale (Backend API)

Requisiti: pip install graphviz
=============================================================================
"""

import os
os.environ["PATH"] += os.pathsep + r"C:\Program Files\Graphviz\bin"

from graphviz import Digraph


# =============================================================================
# FUNZIONI DI UTILITÀ PER STILI C4
# =============================================================================

def c4_person(graph, id, name, description, external=False):
    """Crea un nodo persona C4"""
    color = '#08427B' if not external else '#999999'
    bgcolor = '#438DD5' if not external else '#CCCCCC'
    label = f'<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0">\
        <TR><TD><B>{name}</B></TD></TR>\
        <TR><TD><FONT POINT-SIZE="10">[Persona]</FONT></TD></TR>\
        <TR><TD><FONT POINT-SIZE="9">{description}</FONT></TD></TR>\
        </TABLE>>'
    graph.node(id, label=label, shape='box', style='rounded,filled',
               fillcolor=bgcolor, color=color, fontcolor='white', width='2')


def c4_system(graph, id, name, description, external=False):
    """Crea un nodo sistema C4"""
    color = '#0D47A1' if not external else '#666666'
    bgcolor = '#1565C0' if not external else '#999999'
    label = f'<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0">\
        <TR><TD><B>{name}</B></TD></TR>\
        <TR><TD><FONT POINT-SIZE="10">[Sistema{"" if not external else " Esterno"}]</FONT></TD></TR>\
        <TR><TD><FONT POINT-SIZE="9">{description}</FONT></TD></TR>\
        </TABLE>>'
    graph.node(id, label=label, shape='box', style='rounded,filled',
               fillcolor=bgcolor, color=color, fontcolor='white', width='2.5')


def c4_container(graph, id, name, technology, description):
    """Crea un nodo container C4"""
    label = f'<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0">\
        <TR><TD><B>{name}</B></TD></TR>\
        <TR><TD><FONT POINT-SIZE="10">[Container: {technology}]</FONT></TD></TR>\
        <TR><TD><FONT POINT-SIZE="9">{description}</FONT></TD></TR>\
        </TABLE>>'
    graph.node(id, label=label, shape='box', style='rounded,filled',
               fillcolor='#438DD5', color='#08427B', fontcolor='white', width='2.5')


def c4_database(graph, id, name, technology, description):
    """Crea un nodo database C4"""
    label = f'<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0">\
        <TR><TD><B>{name}</B></TD></TR>\
        <TR><TD><FONT POINT-SIZE="10">[Database: {technology}]</FONT></TD></TR>\
        <TR><TD><FONT POINT-SIZE="9">{description}</FONT></TD></TR>\
        </TABLE>>'
    graph.node(id, label=label, shape='cylinder', style='filled',
               fillcolor='#438DD5', color='#08427B', fontcolor='white', width='2')


def c4_component(graph, id, name, technology, description):
    """Crea un nodo component C4"""
    label = f'<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0">\
        <TR><TD><B>{name}</B></TD></TR>\
        <TR><TD><FONT POINT-SIZE="10">[Component: {technology}]</FONT></TD></TR>\
        <TR><TD><FONT POINT-SIZE="9">{description}</FONT></TD></TR>\
        </TABLE>>'
    graph.node(id, label=label, shape='box', style='rounded,filled',
               fillcolor='#85BBF0', color='#5D9BD3', fontcolor='#000000', width='2.2')


def c4_relation(graph, source, target, description, technology=None):
    """Crea una relazione C4"""
    label = description
    if technology:
        label += f'\n[{technology}]'
    graph.edge(source, target, label=label, fontsize='9', color='#707070')


# =============================================================================
# DIAGRAMMA 1: SYSTEM CONTEXT
# =============================================================================

def genera_system_context():
    """
    Genera il diagramma C4 Level 1 - System Context
    Mostra il sistema CarRent e le sue interazioni con utenti e sistemi esterni
    """
    print("Generazione System Context Diagram...")

    dot = Digraph(comment='C4 System Context - CarRent')
    dot.attr(rankdir='TB', splines='polyline', nodesep='1', ranksep='1.2')
    dot.attr('node', fontname='Arial', fontsize='11')
    dot.attr('edge', fontname='Arial', fontsize='9')

    # Titolo
    dot.attr(label='C4 Model - Level 1: System Context\nSistema Prenotazione Veicoli CarRent S.p.A.',
             labelloc='t', fontsize='16', fontname='Arial Bold')

    # === PERSONE (Attori) ===
    c4_person(dot, 'cliente', 'Cliente',
              'Utente che prenota\\nveicoli per noleggio')

    c4_person(dot, 'operatore', 'Operatore\\nBack-Office',
              'Gestisce prenotazioni\\ne supervisiona il sistema')

    # === SISTEMA PRINCIPALE ===
    c4_system(dot, 'carrent', 'Sistema CarRent',
              'Gestisce prenotazioni,\\nveicoli, clienti e pagamenti')

    # === SISTEMI ESTERNI ===
    c4_system(dot, 'payment_gw', 'Payment Gateway',
              'Elabora pagamenti\\ncon carta di credito', external=True)

    c4_system(dot, 'email_service', 'Email Service',
              'Invia notifiche\\ne conferme via email', external=True)

    c4_system(dot, 'identity', 'Identity Provider',
              'Gestisce autenticazione\\ne autorizzazione', external=True)

    # === RELAZIONI ===
    c4_relation(dot, 'cliente', 'carrent',
                'Cerca veicoli, effettua\\nprenotazioni, paga', 'HTTPS')

    c4_relation(dot, 'operatore', 'carrent',
                'Gestisce prenotazioni,\\nveicoli e clienti', 'HTTPS')

    c4_relation(dot, 'carrent', 'payment_gw',
                'Elabora pagamenti', 'REST API/HTTPS')

    c4_relation(dot, 'carrent', 'email_service',
                'Invia email di conferma', 'SMTP/API')

    c4_relation(dot, 'carrent', 'identity',
                'Autentica utenti', 'OAuth 2.0')

    # Salvataggio
    dot.render('c4_1_system_context', format='png', cleanup=True)
    print("  -> Generato: c4_1_system_context.png")


# =============================================================================
# DIAGRAMMA 2: CONTAINER
# =============================================================================

def genera_container():
    """
    Genera il diagramma C4 Level 2 - Container
    Mostra i container (applicazioni/servizi) che compongono il sistema
    """
    print("Generazione Container Diagram...")

    dot = Digraph(comment='C4 Container - CarRent')
    dot.attr(rankdir='TB', splines='polyline', nodesep='0.8', ranksep='1')
    dot.attr('node', fontname='Arial', fontsize='11')
    dot.attr('edge', fontname='Arial', fontsize='9')

    # Titolo
    dot.attr(label='C4 Model - Level 2: Container Diagram\nSistema Prenotazione Veicoli CarRent S.p.A.',
             labelloc='t', fontsize='16', fontname='Arial Bold')

    # === PERSONE ===
    c4_person(dot, 'cliente', 'Cliente',
              'Utente che prenota veicoli')

    c4_person(dot, 'operatore', 'Operatore Back-Office',
              'Gestisce il sistema')

    # === BOUNDARY SISTEMA CARRENT ===
    with dot.subgraph(name='cluster_carrent') as c:
        c.attr(label='Sistema CarRent [Software System]', style='dashed',
               color='#08427B', bgcolor='#E8F4FD')

        # Frontend Web
        c4_container(c, 'web_app', 'Web Application',
                     'React.js', 'Interfaccia web per\\nclienti e operatori')

        # Mobile App
        c4_container(c, 'mobile_app', 'Mobile App',
                     'React Native', 'App mobile per\\ni clienti')

        # API Gateway
        c4_container(c, 'api_gateway', 'API Gateway',
                     'Kong/Nginx', 'Routing, rate limiting,\\nautenticazione')

        # Backend API
        c4_container(c, 'backend_api', 'Backend API',
                     'Python/FastAPI', 'Logica di business\\nprenotazioni e veicoli')

        # Notification Service
        c4_container(c, 'notification', 'Notification Service',
                     'Python/Celery', 'Gestisce invio\\nnotifiche async')

        # Database
        c4_database(c, 'database', 'Database',
                    'PostgreSQL', 'Dati prenotazioni,\\nveicoli, clienti')

        # Cache
        c4_database(c, 'cache', 'Cache',
                    'Redis', 'Cache sessioni\\ne disponibilita')

    # === SISTEMI ESTERNI ===
    c4_system(dot, 'payment_gw', 'Payment Gateway',
              'Stripe/PayPal', external=True)

    c4_system(dot, 'email_service', 'Email Service',
              'SendGrid', external=True)

    # === RELAZIONI ===
    # Utenti -> Frontend
    c4_relation(dot, 'cliente', 'web_app', 'Usa', 'HTTPS')
    c4_relation(dot, 'cliente', 'mobile_app', 'Usa', 'HTTPS')
    c4_relation(dot, 'operatore', 'web_app', 'Gestisce', 'HTTPS')

    # Frontend -> API Gateway
    c4_relation(dot, 'web_app', 'api_gateway', 'Chiamate API', 'REST/JSON')
    c4_relation(dot, 'mobile_app', 'api_gateway', 'Chiamate API', 'REST/JSON')

    # API Gateway -> Backend
    c4_relation(dot, 'api_gateway', 'backend_api', 'Routing', 'HTTP')

    # Backend -> Database/Cache
    c4_relation(dot, 'backend_api', 'database', 'Legge/Scrive', 'SQL')
    c4_relation(dot, 'backend_api', 'cache', 'Cache', 'Redis Protocol')

    # Backend -> Notification
    c4_relation(dot, 'backend_api', 'notification', 'Eventi', 'Message Queue')

    # Backend/Notification -> Esterni
    c4_relation(dot, 'backend_api', 'payment_gw', 'Pagamenti', 'REST API')
    c4_relation(dot, 'notification', 'email_service', 'Invia email', 'SMTP')

    # Salvataggio
    dot.render('c4_2_container', format='png', cleanup=True)
    print("  -> Generato: c4_2_container.png")


# =============================================================================
# DIAGRAMMA 3: COMPONENT
# =============================================================================

def genera_component():
    """
    Genera il diagramma C4 Level 3 - Component
    Mostra i componenti interni del Backend API
    """
    print("Generazione Component Diagram...")

    dot = Digraph(comment='C4 Component - Backend API')
    dot.attr(rankdir='TB', splines='polyline', nodesep='0.6', ranksep='0.8')
    dot.attr('node', fontname='Arial', fontsize='10')
    dot.attr('edge', fontname='Arial', fontsize='8')

    # Titolo
    dot.attr(label='C4 Model - Level 3: Component Diagram\nBackend API - Sistema Prenotazione Veicoli',
             labelloc='t', fontsize='16', fontname='Arial Bold')

    # === ELEMENTI ESTERNI AL CONTAINER ===
    c4_container(dot, 'api_gateway', 'API Gateway',
                 'Kong', 'Routing richieste')

    c4_database(dot, 'database', 'Database',
                'PostgreSQL', 'Storage dati')

    c4_database(dot, 'cache', 'Cache',
                'Redis', 'Cache')

    c4_system(dot, 'payment_gw', 'Payment Gateway',
              'Stripe', external=True)

    # === BOUNDARY BACKEND API ===
    with dot.subgraph(name='cluster_backend') as b:
        b.attr(label='Backend API [Container: Python/FastAPI]', style='dashed',
               color='#08427B', bgcolor='#E8F4FD')

        # Controllers (API Layer)
        c4_component(b, 'booking_controller', 'Booking Controller',
                     'FastAPI Router', 'Gestisce endpoint\\nprenotazioni')

        c4_component(b, 'vehicle_controller', 'Vehicle Controller',
                     'FastAPI Router', 'Gestisce endpoint\\nveicoli')

        c4_component(b, 'customer_controller', 'Customer Controller',
                     'FastAPI Router', 'Gestisce endpoint\\nclienti')

        c4_component(b, 'payment_controller', 'Payment Controller',
                     'FastAPI Router', 'Gestisce endpoint\\npagamenti')

        # Services (Business Logic Layer)
        c4_component(b, 'booking_service', 'Booking Service',
                     'Python Class', 'Logica prenotazioni:\\nverifica, crea, conferma')

        c4_component(b, 'availability_service', 'Availability Service',
                     'Python Class', 'Verifica disponibilita\\nveicoli per date')

        c4_component(b, 'pricing_service', 'Pricing Service',
                     'Python Class', 'Calcola preventivi\\ne tariffe')

        c4_component(b, 'payment_service', 'Payment Service',
                     'Python Class', 'Elabora pagamenti\\nvia gateway esterno')

        c4_component(b, 'notification_service', 'Notification Service',
                     'Python Class', 'Invia conferme\\ne notifiche')

        # Repositories (Data Access Layer)
        c4_component(b, 'booking_repo', 'Booking Repository',
                     'SQLAlchemy', 'CRUD prenotazioni\\nsul database')

        c4_component(b, 'vehicle_repo', 'Vehicle Repository',
                     'SQLAlchemy', 'CRUD veicoli\\nsul database')

        c4_component(b, 'customer_repo', 'Customer Repository',
                     'SQLAlchemy', 'CRUD clienti\\nsul database')

    # === RELAZIONI ===

    # API Gateway -> Controllers
    c4_relation(dot, 'api_gateway', 'booking_controller', 'HTTP Request')
    c4_relation(dot, 'api_gateway', 'vehicle_controller', 'HTTP Request')
    c4_relation(dot, 'api_gateway', 'customer_controller', 'HTTP Request')
    c4_relation(dot, 'api_gateway', 'payment_controller', 'HTTP Request')

    # Controllers -> Services
    c4_relation(dot, 'booking_controller', 'booking_service', 'Usa')
    c4_relation(dot, 'booking_controller', 'availability_service', 'Usa')
    c4_relation(dot, 'booking_controller', 'pricing_service', 'Usa')
    c4_relation(dot, 'vehicle_controller', 'availability_service', 'Usa')
    c4_relation(dot, 'payment_controller', 'payment_service', 'Usa')

    # Services -> Services
    c4_relation(dot, 'booking_service', 'availability_service', 'Verifica')
    c4_relation(dot, 'booking_service', 'pricing_service', 'Calcola')
    c4_relation(dot, 'booking_service', 'payment_service', 'Paga')
    c4_relation(dot, 'booking_service', 'notification_service', 'Notifica')

    # Services -> Repositories
    c4_relation(dot, 'booking_service', 'booking_repo', 'Usa')
    c4_relation(dot, 'availability_service', 'vehicle_repo', 'Usa')
    c4_relation(dot, 'booking_service', 'customer_repo', 'Usa')

    # Repositories -> Database
    c4_relation(dot, 'booking_repo', 'database', 'SQL')
    c4_relation(dot, 'vehicle_repo', 'database', 'SQL')
    c4_relation(dot, 'customer_repo', 'database', 'SQL')

    # Services -> External
    c4_relation(dot, 'availability_service', 'cache', 'Cache')
    c4_relation(dot, 'payment_service', 'payment_gw', 'REST API')

    # Salvataggio
    dot.render('c4_3_component', format='png', cleanup=True)
    print("  -> Generato: c4_3_component.png")


# =============================================================================
# MAIN
# =============================================================================

def main():
    """Funzione principale che genera tutti e tre i diagrammi C4"""
    print("=" * 60)
    print("GENERAZIONE DIAGRAMMI C4 - CarRent S.p.A.")
    print("Sistema Prenotazione Veicoli")
    print("=" * 60)
    print()

    # Genera i tre livelli C4
    genera_system_context()
    genera_container()
    genera_component()

    print()
    print("=" * 60)
    print("GENERAZIONE COMPLETATA!")
    print("File generati:")
    print("  - c4_1_system_context.png")
    print("  - c4_2_container.png")
    print("  - c4_3_component.png")
    print("=" * 60)


if __name__ == '__main__':
    main()

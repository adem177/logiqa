import os


def get_mysql_connection_options(include_database=True):
    options = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', ''),
        'port': int(os.getenv('DB_PORT', '3306')),
    }

    if include_database:
        options['database'] = os.getenv('DB_NAME', 'logiqa')

    use_ssl = os.getenv('DB_SSL', '').strip().lower() in {'1', 'true', 'yes', 'on'}
    if use_ssl:
        # DB_SSL_CA est optionnel : sans lui, le magasin de certificats
        # système par défaut fait foi (cas de TiDB Cloud, qui utilise un
        # certificat public).
        ssl_ca = os.getenv('DB_SSL_CA')

        options.update({
            'ssl_verify_cert': True,
            'ssl_verify_identity': True,
        })
        if ssl_ca:
            options['ssl_ca'] = ssl_ca

    return options

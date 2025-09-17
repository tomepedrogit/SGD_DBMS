import flask
import logging
import psycopg2
app = flask.Flask(__name__)

StatusCodes = {
    'success': 200,
    'api_error': 400,
    'internal_error': 500
}

def db_connection():
    db = psycopg2.connect(
        user='postgres',
        password='postgres',
        host='127.0.0.1',
        port='5432',
        database='Trabalho'
    )

    return db

@app.route('/')
def landing_page():
    return '''
        REST API Landing Page <br/><br/>
        Check the sources for instructions on how to use the endpoints<br/><br/>
        SGD 2021 Team<br/><br/>
    '''



##
## Demo GET
##
## Obtain all stores in JSON format
##
## To use it, access:
##
## http://localhost:8080/loja/
##


@app.route('/loja/', methods=['GET'], strict_slashes=True)
def get_all_stores():
    logger.info('GET /loja')

    conn = db_connection()
    cur = conn.cursor()

    try:
        cur.execute('SELECT store_adress,store_phone FROM loja')
        rows = cur.fetchall()

        logger.debug('GET /loja - parse')
        Results = []
        for row in rows:
            logger.debug(row)
            content = {'store_adress': (row[0]), 'store_phone': row[1]}
            Results.append(content)  # appending to the payload to be returned

        response = {'status': StatusCodes['success'], 'results': Results}

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(f'GET /loja - error: {error}')
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)


##
## Demo GET
##
## Obtain all clients in JSON format
##
## To use it, access:
##
## http://localhost:8080/cliente/
##


@app.route('/cliente/', methods=['GET'], strict_slashes=True)
def get_all_clientes():
    logger.info('GET /cliente')

    conn = db_connection()
    cur = conn.cursor()

    try:
        cur.execute('SELECT nome,adress,cliente_nif,phone_num FROM cliente')
        rows = cur.fetchall()

        logger.debug('GET /cliente - parse')
        Results = []
        for row in rows:
            logger.debug(row)
            content = {'nome': (row[0]), 'adress': row[1], 'cliente_nif' : row[2], 'phone_num' : row[3]}
            Results.append(content)  # appending to the payload to be returned

        response = {'status': StatusCodes['success'], 'results': Results}

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(f'GET /cliente - error: {error}')
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)

##
## Demo GET
##
## Obtain all products in JSON format
##
## To use it, access:
##
## http://localhost:8080/produto/
##


@app.route('/produto/', methods=['GET'], strict_slashes=True)
def get_all_products():
    logger.info('GET /produto')

    conn = db_connection()
    cur = conn.cursor()

    try:
        cur.execute('SELECT product_id,type,prod_name,price FROM produto')
        rows = cur.fetchall()

        logger.debug('GET /produto - parse')
        Results = []
        for row in rows:
            logger.debug(row)
            content = {'product_id': (row[0]), 'type': row[1], 'prod_name': row[2],'price': row[3]}
            Results.append(content)  # appending to the payload to be returned

        response = {'status': StatusCodes['success'], 'results': Results}

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(f'GET /produto - error: {error}')
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)

##
## Demo GET
##
## Obtain all purchases in JSON format
##
## To use it, access:
##
## http://localhost:8080/purchase/
##

@app.route('/purchase/', methods=['GET'], strict_slashes=True)
def get_all_purchase():
    logger.info('GET /purchase')

    conn = db_connection()
    cur = conn.cursor()

    try:
        cur.execute('SELECT compra_id, purchase_date, empregado_caixa_funcionarios_nif, loja_store_adress, purchase_value FROM purchase')
        rows = cur.fetchall()

        logger.debug('GET /purchase - parse')
        Results = []
        for row in rows:
            logger.debug(row)
            content = {'compra_id': (row[0]), 'purchase_date': row[1], 'empregado_caixa_funcionarios_nif': row[2], 'loja_store_adress': row[3], 'purchase_value': row[4]}
            Results.append(content)  # appending to the payload to be returned

        response = {'status': StatusCodes['success'], 'results': Results}

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(f'GET /purchase - error: {error}')
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)

##
## Demo GET
##
## Obtain all quant_prod in JSON format
##
## To use it, access:
##
## http://localhost:8080/quant_prod/
##

@app.route('/quant_prod/', methods=['GET'], strict_slashes=True)
def get_all_quant_prod():
    logger.info('GET /quant_prod')

    conn = db_connection()
    cur = conn.cursor()

    try:
        cur.execute('SELECT quantidade, produto_product_id, purchase_compra_id FROM quant_prod')
        rows = cur.fetchall()

        logger.debug('GET /quant_prod - parse')
        Results = []
        for row in rows:
            logger.debug(row)
            content = {'quantidade': (row[0]), 'produto_product_id': row[1], 'purchase_compra_id': row[2]}
            Results.append(content)  # appending to the payload to be returned

        response = {'status': StatusCodes['success'], 'results': Results}

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(f'GET /quant_prod - error: {error}')
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)

##
## Demo GET
##
## Obtain loja with loja_address <store_adress>
##
## To use it, access:
##
## http://localhost:8080/loja/Avenida Raul Castro 4, Lote 14, 0794-644, Porto, Lisboa, Portugal/
##
@app.route('/loja/<store_adress>', methods=['GET'])
def get_store_adress(store_adress):
    logger.info('GET /loja/<store_adress>')

    logger.debug(f'store_adress: {store_adress}')

    conn = db_connection()
    cur = conn.cursor()

    try:
        cur.execute('SELECT store_adress, store_phone FROM loja where store_adress = %s', (store_adress,))
        rows = cur.fetchall()

        row = rows[0]

        logger.debug('GET /loja/<store_adress> - parse')
        logger.debug(row)
        content = {'store_adress': (row[0]), 'store_phone': row[1]}

        response = {'status': StatusCodes['success'], 'results': content}

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(f'GET /loja/<store_adress> - error: {error}')
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)


##
## Demo POST
##
## Add a new loja in a JSON payload
##
## To use it, you need to use postman or curl:
##
## curl -X POST http://localhost:8080/loja/ -H 'Content-Type: application/json' -d '{'store_adress': 'Polo II',  'store_phone': '911'}'
##

@app.route('/loja/', methods=['POST'])
def add_loja():
    logger.info('POST /loja')
    payload = flask.request.get_json()

    conn = db_connection()
    cur = conn.cursor()

    logger.debug(f'POST /loja - payload: {payload}')

    # do not forget to validate every argument, e.g.,:
    if 'store_adress' not in payload:
        response = {'status': StatusCodes['api_error'], 'results': 'store_adress value not in payload'}
        return flask.jsonify(response)

    # parameterized queries, good for security and performance
    statement = 'INSERT INTO loja (store_adress,store_phone) VALUES (%s, %s)'
    values = (payload['store_adress'], payload['store_phone'])


    try:
        cur.execute(statement, values)

        # commit the transaction
        conn.commit()
        response = {'status': StatusCodes['success'], 'results': f'Inserted loja {payload["store_adress"]}'}

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(f'POST /loja - error: {error}')
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

        # an error occurred, rollback
        conn.rollback()

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)

#
## Demo PUT
##
## Update a department based on a JSON payload
##
## To use it, you need to use postman or curl:
##
## curl -X PUT http://localhost:8080/loja/ -H 'Content-Type: application/json' -d '{'store_adress': Polo II, 'store_phone': '112'}'
##

@app.route('/loja/<store_adress>', methods=['PUT'])
def update_loja(store_adress):
    logger.info('PUT /loja/<store_adress>')
    payload = flask.request.get_json()

    conn = db_connection()
    cur = conn.cursor()

    logger.debug(f'PUT /loja/<store_adress> - payload: {payload}')

    if 'store_adress' not in payload:
        response = {'status': StatusCodes['api_error'], 'results': 'store_adress is required to update'}
        return flask.jsonify(response)

    statement = 'UPDATE loja SET store_adress = %s WHERE store_adress = %s'
    values = (payload['store_adress'], store_adress)

    try:
        res = cur.execute(statement, values)
        response = {'status': StatusCodes['success'], 'results': f'Updated: {cur.rowcount}'}

        # commit the transaction
        conn.commit()

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(error)
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

        # an error occurred, rollback
        conn.rollback()

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)

## Atualizar detalhes produto
##
## Update a product based on a JSON payload
##
## To use it, you need to use postman or curl:
##
## curl -X PUT http://localhost:8080/produto/ -H 'Content-Type: application/json' -d '{'product_id': 90000000, 'type': '112','prod_name': 'prod_00', 'price':120}'
##

@app.route('/produto/<product_id>', methods=['PUT'])
def update_produto(product_id):
    logger.info('PUT /produto/<product_id>')
    payload = flask.request.get_json()

    conn = db_connection()
    cur = conn.cursor()

    logger.debug(f'PUT /produto/<product_id> - payload: {payload}')

    if 'type' not in payload:
        response = {'status': StatusCodes['api_error'], 'results': 'type is required to update'}
        return flask.jsonify(response)
    if 'prod_name' not in payload:
        response = {'status': StatusCodes['api_error'], 'results': 'prod_name is required to update'}
        return flask.jsonify(response)
    if 'price' not in payload:
        response = {'status': StatusCodes['api_error'], 'results': 'price is required to update'}
        return flask.jsonify(response)

    statement = 'UPDATE produto SET  type = %s, prod_name = %s, price = %s WHERE product_id = %s'
    values = (payload['type'],payload['prod_name'],payload['price'],product_id)

    try:
        res = cur.execute(statement, values)
        response = {'status': StatusCodes['success'], 'results': f'Updated: {cur.rowcount}'}

        # commit the transaction
        conn.commit()

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(error)
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

        # an error occurred, rollback
        conn.rollback()

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)


##
##  Pesquisar produto segundo o Prod_name
##
## Obtain all products in JSON format
##
## To use it, access:
##
## http://localhost:8080/produto/Prod_name
##

#
# @app.route('/produto/<prod_name>', methods=['GET'], strict_slashes=True)
# def get_product_by_name(prod_name):
#     logger.info('GET /produto/<prod_name>')
#
#     logger.debug(f'prod_name: {prod_name}')
#
#     conn = db_connection()
#     cur = conn.cursor()
#
#     try:
#         cur.execute('SELECT product_id,type,prod_name,price FROM produto WHERE prod_name = %s ',(prod_name,))
#         rows = cur.fetchall()
#
#         row = rows[0]
#
#         logger.debug('GET /produto/<prod_name> - parse')
#         logger.debug(row)
#         content = {'product_id': (row[0]), 'type': row[1], 'prod_name':(row[2]), 'price':row[3]}
#
#         response = {'status': StatusCodes['success'], 'results': content}
#
#     except (Exception, psycopg2.DatabaseError) as error:
#         logger.error(f'GET /produto/<prod_name> - error: {error}')
#         response = {'status': StatusCodes['internal_error'], 'results': str(error)}
#
#     finally:
#         if conn is not None:
#             conn.close()
#
#     return flask.jsonify(response)


##
##  Pesquisar produto pelo ID
##
## Obtain all products in JSON format
##
## To use it, access:
##
## http://localhost:8080/produto/product_id
##


@app.route('/produto/<product_id>', methods=['GET'], strict_slashes=True)
def get_product_by_id(product_id):
    logger.info('GET /produto/<product_id>')

    logger.debug(f'product_id: {product_id}')

    conn = db_connection()
    cur = conn.cursor()

    try:
        cur.execute('SELECT product_id,type,prod_name,price FROM produto WHERE product_id = %s ',(product_id,))
        rows = cur.fetchall()

        row = rows[0]

        logger.debug('GET /produto/<product_id> - parse')
        logger.debug(row)
        content = {'product_id': (row[0]), 'type': row[1], 'prod_name':row[2], 'price':row[3]}

        response = {'status': StatusCodes['success'], 'results': content}

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(f'GET /produto/<product_id> - error: {error}')
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)


##
## Demo POST
##
## Add a new cliente in a JSON payload
##
##
##

@app.route('/cliente/', methods=['POST'])
def add_cliente():
    logger.info('POST /cliente')
    payload = flask.request.get_json()

    conn = db_connection()
    cur = conn.cursor()

    logger.debug(f'POST /cliente - payload: {payload}')

    # do not forget to validate every argument, e.g.,:
    if 'cliente_nif' not in payload:
        response = {'status': StatusCodes['api_error'], 'results': 'cliente_nif value not in payload'}
        return flask.jsonify(response)

    # parameterized queries, good for security and performance
    statement = 'INSERT INTO cliente (nome,adress,cliente_nif,phone_num) VALUES (%s, %s,%s,%s)'
    values = (payload['nome'], payload['adress'],payload['cliente_nif'],payload['phone_num'])


    try:
        cur.execute(statement, values)

        # commit the transaction
        conn.commit()
        response = {'status': StatusCodes['success'], 'results': f'Inserted cliente {payload["cliente_nif"]}'}

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(f'POST /cliente - error: {error}')
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

        # an error occurred, rollback
        conn.rollback()

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)

##
## Demo POST
##
## Add a new compra in a JSON payload
##
##
##

@app.route('/purchase/', methods=['POST'])
def add_compra():
    logger.info('POST /purchase')
    payload = flask.request.get_json()

    conn = db_connection()
    cur = conn.cursor()

    logger.debug(f'POST /purchase - payload: {payload}')

    # do not forget to validate every argument, e.g.,:
    if 'compra_id' not in payload:
        response = {'status': StatusCodes['api_error'], 'results': 'compra_id value not in payload'}
        return flask.jsonify(response)

    # parameterized queries, good for security and performance
    statement = 'INSERT INTO purchase(compra_id,purchase_date,empregado_caixa_funcionarios_nif,loja_store_adress,purchase_value) VALUES (%s, %s,%s,%s,%s)'
    values = (payload['compra_id'], payload['purchase_date'],payload['empregado_caixa_funcionarios_nif'],payload['loja_store_adress'],payload['purchase_value'])

    try:
        cur.execute(statement, values)

        # commit the transaction
        conn.commit()
        response = {'status': StatusCodes['success'], 'results': f'Inserted purchase {payload["compra_id"]}'}

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(f'POST /purchase - error: {error}')
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

        # an error occurred, rollback
        conn.rollback()

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)

# Devido a um erro que iria forçar eliminar quase tudo na base_dados que é o facto de não ter sido feita a criação da coluna que introduz todos os produtos feitos numa
# compra na tabela purchase, decidimos adicionar o comando de como seria feito a adição com essa coluna no pedaço de código abaixo
#
# @app.route('/purchase/', methods=['POST'])
# def add_compra():
#     logger.info('POST /purchase')
#     payload = flask.request.get_json()
#
#     conn = db_connection()
#     cur = conn.cursor()
#
#     logger.debug(f'POST /purchase - payload: {payload}')
#
#     # do not forget to validate every argument, e.g.,:
#     if 'compra_id' not in payload:
#         response = {'status': StatusCodes['api_error'], 'results': 'compra_id value not in payload'}
#         return flask.jsonify(response)
#
#     # parameterized queries, good for security and performance
#     statement = 'INSERT INTO purchase(compra_id,purchase_date,empregado_caixa_funcionarios_nif,loja_store_adress,purchase_value,prods_comprados) VALUES (%s, %s,%s,%s,%s,%s)'
#     values = (payload['compra_id'], payload['purchase_date'],payload['empregado_caixa_funcionarios_nif'],payload['loja_store_adress'],payload['purchase_value'],payload['prods_comprados'])
#
#     try:
#         cur.execute(statement, values)
#
#         # commit the transaction
#         conn.commit()
#         response = {'status': StatusCodes['success'], 'results': f'Inserted purchase {payload["compra_id"]}'}
#
#     except (Exception, psycopg2.DatabaseError) as error:
#         logger.error(f'POST /purchase - error: {error}')
#         response = {'status': StatusCodes['internal_error'], 'results': str(error)}
#
#         # an error occurred, rollback
#         conn.rollback()
#
#     finally:
#         if conn is not None:
#             conn.close()
#
#     return flask.jsonify(response)




##
##  Pesquisar compras pela data
##
## Obtain all products in JSON format
##
##


@app.route('/purchase/<purchase_date>', methods=['GET'], strict_slashes=True)
def get_purchase_by_date(purchase_date):
    logger.info('GET /purchase/<purchase_date>')

    logger.debug(f'purchase_date: {purchase_date}')

    conn = db_connection()
    cur = conn.cursor()

    try:
        cur.execute('SELECT compra_id,purchase_date,empregado_caixa_funcionarios_nif,loja_store_adress,purchase_value,prods_comprados FROM purchase WHERE purchase_date = %s ',(purchase_date,))
        rows = cur.fetchall()

        row = rows[0]

        logger.debug('GET /purchase/<purchase_date> - parse')
        logger.debug(row)
        content = {'compra_id': (row[0]), 'purchase_date': row[1], 'empregado_caixa':row[2], 'empregado_caixa_funcionarios_nif':row[3],'loja_store_adress': row[4],'purchase_value':row[5],'prods_comprados':row[5]}

        response = {'status': StatusCodes['success'], 'results': content}

    except (Exception, psycopg2.DatabaseError) as error:
        logger.error(f'GET /purchase/<purchase_date> - error: {error}')
        response = {'status': StatusCodes['internal_error'], 'results': str(error)}

    finally:
        if conn is not None:
            conn.close()

    return flask.jsonify(response)

if __name__ == '__main__':
    # set up logging
    logging.basicConfig(filename='log_file.log')
    logger = logging.getLogger('logger')
    logger.setLevel(logging.DEBUG)
    ch = logging.StreamHandler()
    ch.setLevel(logging.DEBUG)

    # create formatter
    formatter = logging.Formatter('%(asctime)s [%(levelname)s]:  %(message)s', '%H:%M:%S')
    ch.setFormatter(formatter)
    logger.addHandler(ch)

    host = '127.0.0.1'
    port = 8080
    app.run(host=host, debug=True, threaded=True, port=port)
    logger.info(f'API v1.0 online: http://{host}:{port}')


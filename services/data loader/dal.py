from sqlalchemy import create_engine, text


DATABASE_URL = "mysql+pymysql://itai:6855@localhost:3306/sampelDB"
engine = create_engine(DATABASE_URL)
conn = engine.connect()

def get_all_data():

    query = text("SELECT * FROM data")
    result = conn.execute(query)
    return [dict(row) for row in result]

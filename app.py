from flask import Flask, jsonify, request, send_file
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, Session
import pandas as pd
from io import BytesIO

app = Flask(__name__)

# Database configuration
DATABASE_URI = 'mysql+pymysql://res_apdev3080:rACKtARiaNdOzoidElaNDICkErOnABi#@10.205.2.9:6033/aud_2f533ec9_fd63_48ae_8748_77a03f155409'

engine = create_engine(DATABASE_URI)
Base = declarative_base()

class DataAttribute(Base):
    __tablename__ = 'dataattributes'
    DataAttributeID = Column(Integer, primary_key=True)
    UIPrintableName = Column(String)
    SOLRFieldName = Column(String)
    DepartmentID = Column(Integer)

@app.route('/')
def home():
    return '''
    <h1>Data Download</h1>
    <p>Click to download: <a href="/api/dataattributes?format=csv&department_id=1" download>Download CSV</a></p>
    '''

@app.route('/api/dataattributes', methods=['GET'])
def data_attributes():
    try:
        department_id = request.args.get('department_id', 1, type=int)
        format_type = request.args.get('format', 'json')
        
        with Session(engine) as session:
            query = session.query(
                DataAttribute.DataAttributeID, 
                DataAttribute.UIPrintableName, 
                DataAttribute.SOLRFieldName
            ).filter(DataAttribute.DepartmentID == department_id)
            
            results = query.all()
            
            if format_type.lower() == 'csv':
                df = pd.DataFrame(results)
                csv_buffer = BytesIO()
                df.to_csv(csv_buffer, index=False)
                csv_buffer.seek(0)
                
                return send_file(
                    csv_buffer,
                    mimetype='text/csv',
                    as_attachment=True,
                    download_name=f'data_{department_id}.csv'
                )
            else:
                data = [
                    {
                        'DataAttributeID': row.DataAttributeID,
                        'UIPrintableName': row.UIPrintableName,
                        'SOLRFieldName': row.SOLRFieldName
                    }
                    for row in results
                ]
                
                return jsonify(data)
                
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Starting API...")
    print("Download link: http://localhost:5000/")
    app.run(debug=True, host='0.0.0.0', port=5000)
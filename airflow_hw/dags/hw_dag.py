import datetime as dt
from airflow.models import DAG
from airflow.operators.bash import BashOperator

args = {
    'owner': 'airflow',
    'start_date': dt.datetime(2022, 6, 10),
    'retries': 1,
    'retry_delay': dt.timedelta(minutes=1),
    'depends_on_past': False,
}

with DAG(
        dag_id='car_price_prediction',
        schedule="00 15 * * *",
        default_args=args,
) as dag:
    pipeline = BashOperator(
        task_id='pipeline',
        bash_command='cd /home/san/airflow-docker/airflow_hw && python modules/pipeline.py'
    )
    predict = BashOperator(
        task_id='predict',
        bash_command='cd /home/san/airflow-docker/airflow_hw && python modules/predict.py'
    )


    pipeline >> predict
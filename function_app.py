import azure.functions as func
import logging

app = func.FunctionApp()

@app.function_name(name="hello_nik")
@app.route(route="hello_nik")
def hello_nik(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')
    return func.HttpResponse(
        "Hello Nik!",
        status_code=200
    )
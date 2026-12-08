import httpx

props = httpx.get("http://llm:8080/props").json()
mlflow.log_params({
    "servidor": props.get("build_info", "?"),
    "pesos": props["model_path"].rsplit("/", 1)[-1]})

def pode_promover(nova, atual):
    return (nova["acerto"] >= atual["acerto"]
            and nova["segundos"] <= 1.5 * atual["segundos"])

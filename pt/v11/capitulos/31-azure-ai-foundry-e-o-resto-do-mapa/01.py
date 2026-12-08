def no_foundry(recurso, modelo="claude-haiku-5-5"):
    from anthropic import AnthropicFoundry
    return Claude(AnthropicFoundry(resource=recurso), modelo)

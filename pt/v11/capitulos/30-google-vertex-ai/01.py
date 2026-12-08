def no_vertex(projeto, regiao, modelo="claude-haiku-5-5"):
    from anthropic import AnthropicVertex
    return Claude(AnthropicVertex(project_id=projeto,
                                  region=regiao), modelo)

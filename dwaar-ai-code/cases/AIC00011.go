package llm

import openai "github.com/sashabaranov/go-openai"

func NewClient() *openai.Client {
	return openai.NewClient("sk-bC5FLKP1HhdIh1oux2JpzjDtviQAUlXXFrA392aEEvyqloR1")
}

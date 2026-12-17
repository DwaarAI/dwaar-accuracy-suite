package llm

import (
	"os"

	openai "github.com/sashabaranov/go-openai"
)

func NewClient() *openai.Client {
	return openai.NewClient(os.Getenv("OPENAI_API_KEY"))
}

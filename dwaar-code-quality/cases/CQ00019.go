package config

type Server struct {
	Port int
}

func (s *Server) SetPort(port int) {
	s.Port = port
}

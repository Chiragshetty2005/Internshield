import React from 'react';
import { Container, Row, Col } from 'react-bootstrap';

function Footer() {
  return (
    <footer className="footer">
      <Container>
        <Row>
          <Col md={6}>
            <h5>InternShield</h5>
            <p className="mb-0">
              Protecting students from internship scams through AI-powered analysis.
            </p>
          </Col>
          <Col md={6} className="text-md-end">
            <p className="mb-0">
              © 2024 InternShield. Made with ❤️ for student safety.
            </p>
            <small className="text-muted">
              Always verify internship opportunities through official channels.
            </small>
          </Col>
        </Row>
      </Container>
    </footer>
  );
}

export default Footer;
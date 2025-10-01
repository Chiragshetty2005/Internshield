import React from 'react';
import { Navbar, Nav, Container } from 'react-bootstrap';
import { LinkContainer } from 'react-router-bootstrap';

function Header() {
  return (
    <Navbar className="navbar" expand="lg" sticky="top" style={{minHeight: '70px'}}>
      <Container>
        <LinkContainer to="/">
          <Navbar.Brand className="d-flex align-items-center" style={{fontSize: '1.8rem', fontWeight: '800'}}>
            <span className="me-2" style={{fontSize: '2rem'}}>🛡️</span>
            <span style={{
              background: 'var(--primary-gradient)',
              WebkitBackgroundClip: 'text',
              WebkitTextFillColor: 'transparent',
              backgroundClip: 'text'
            }}>
              InternShield
            </span>
          </Navbar.Brand>
        </LinkContainer>
        
        <Navbar.Toggle aria-controls="basic-navbar-nav" />
        <Navbar.Collapse id="basic-navbar-nav">
          <Nav className="ms-auto">
            <LinkContainer to="/">
              <Nav.Link className="nav-link px-3" style={{fontWeight: '600', color: 'var(--text-primary)'}}>
                🏠 Home
              </Nav.Link>
            </LinkContainer>
            <LinkContainer to="/analyze">
              <Nav.Link className="nav-link px-3" style={{fontWeight: '600', color: 'var(--text-primary)'}}>
                🔍 Analyze
              </Nav.Link>
            </LinkContainer>
            <Nav.Link 
              className="nav-link px-3" 
              style={{fontWeight: '600', color: 'var(--text-primary)'}}
              href="#"
            >
              📚 Learn
            </Nav.Link>
          </Nav>
        </Navbar.Collapse>
      </Container>
    </Navbar>
  );
}

export default Header;
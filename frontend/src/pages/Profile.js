import React from 'react';
import { useAuth } from '../contexts/AuthContext';

function Profile() {
  const { user } = useAuth();

  if (!user) {
    return <div className="container">Por favor inicia sesión</div>;
  }

  return (
    <div className="container">
      <div className="card">
        <h2>Mi Perfil</h2>
        <div style={{ marginTop: '1rem' }}>
          <p><strong>Email:</strong> {user.email}</p>
          <p><strong>ID:</strong> {user.id}</p>
        </div>
      </div>
    </div>
  );
}

export default Profile;
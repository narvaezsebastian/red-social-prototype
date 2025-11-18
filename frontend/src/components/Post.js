import React from 'react';

function Post({ post, onLike, onUnlike }) {
  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('es-ES', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const getInitials = (name) => {
    return name
      .split(' ')
      .map(part => part[0])
      .join('')
      .toUpperCase()
      .slice(0, 2);
  };

  return (
    <div className="card post">
      <div className="post-header">
        <div className="post-avatar">
          {post.avatar_url ? (
            <img src={post.avatar_url} alt={post.full_name} />
          ) : (
            getInitials(post.full_name)
          )}
        </div>
        <div className="post-user-info">
          <div className="post-username">{post.full_name}</div>
          <div className="post-date">{formatDate(post.created_at)}</div>
        </div>
      </div>
      
      <div className="post-content">
        {post.content}
      </div>
      
      {post.image_url && (
        <div className="post-image">
          <img src={post.image_url} alt="Post" style={{ maxWidth: '100%', borderRadius: '5px' }} />
        </div>
      )}
      
      <div className="post-actions">
        <button
          className={`like-btn ${post.user_has_liked ? 'liked' : ''}`}
          onClick={() => post.user_has_liked ? onUnlike(post.id) : onLike(post.id)}
        >
          ❤️ {post.likes_count}
        </button>
      </div>
    </div>
  );
}

export default Post;
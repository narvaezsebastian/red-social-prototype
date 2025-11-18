import React, { useState, useEffect } from 'react';
import { useAuth } from '../contexts/AuthContext';
import { supabase } from '../config/supabase';
import CreatePost from '../components/CreatePost';
import Post from '../components/Post';

function Home() {
  const { user } = useAuth();
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchPosts();
  }, []);

  const fetchPosts = async () => {
    try {
      setLoading(true);
      setError('');
      
      console.log('🔄 Obteniendo posts...');
      
      const { data, error } = await supabase
        .from('posts')
        .select(`
          *,
          profiles:user_id (
            username,
            full_name,
            avatar_url
          )
        `)
        .order('created_at', { ascending: false });

      if (error) {
        console.error('❌ Error de Supabase:', error);
        throw error;
      }

      console.log(`📄 Posts recibidos:`, data);

      // Si no hay posts, mostrar mensaje
      if (!data || data.length === 0) {
        console.log('ℹ️ No hay posts disponibles');
        setPosts([]);
        return;
      }

      // Obtener likes para cada post
      const postsWithLikes = await Promise.all(
        data.map(async (post) => {
          try {
            // Obtener conteo de likes
            const { count: likesCount, error: likesError } = await supabase
              .from('likes')
              .select('*', { count: 'exact', head: true })
              .eq('post_id', post.id);

            if (likesError) throw likesError;

            // Verificar si el usuario actual dio like
            let userHasLiked = false;
            if (user) {
              const { data: userLike } = await supabase
                .from('likes')
                .select('id')
                .eq('post_id', post.id)
                .eq('user_id', user.id)
                .single();

              userHasLiked = !!userLike;
            }

            return {
              ...post,
              username: post.profiles?.username || 'Usuario',
              full_name: post.profiles?.full_name || 'Usuario',
              avatar_url: post.profiles?.avatar_url || null,
              likes_count: likesCount || 0,
              user_has_liked: userHasLiked
            };
          } catch (postError) {
            console.error(`Error procesando post ${post.id}:`, postError);
            return {
              ...post,
              username: post.profiles?.username || 'Usuario',
              full_name: post.profiles?.full_name || 'Usuario',
              avatar_url: post.profiles?.avatar_url || null,
              likes_count: 0,
              user_has_liked: false
            };
          }
        })
      );

      console.log('✅ Posts procesados:', postsWithLikes);
      setPosts(postsWithLikes);
      
    } catch (error) {
      console.error('❌ Error obteniendo posts:', error);
      setError('Error al cargar los posts: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  const handleLike = async (postId) => {
    if (!user) {
      alert('Por favor inicia sesión para dar like');
      return;
    }

    try {
      const { error } = await supabase
        .from('likes')
        .insert({ post_id: postId, user_id: user.id });

      if (error) throw error;
      
      // Recargar posts
      fetchPosts();
    } catch (error) {
      console.error('Error dando like:', error);
      alert('Error al dar like: ' + error.message);
    }
  };

  const handleUnlike = async (postId) => {
    if (!user) return;

    try {
      const { error } = await supabase
        .from('likes')
        .delete()
        .eq('post_id', postId)
        .eq('user_id', user.id);

      if (error) throw error;
      
      // Recargar posts
      fetchPosts();
    } catch (error) {
      console.error('Error quitando like:', error);
      alert('Error al quitar like: ' + error.message);
    }
  };

  if (loading) {
    return (
      <div className="container">
        <div className="card">
          <p>Cargando posts...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="container">
      {error && (
        <div className="card" style={{ background: '#fff3f3', borderColor: '#ffcdd2' }}>
          <p style={{ color: '#d32f2f' }}>{error}</p>
        </div>
      )}
      
      {user && <CreatePost onPostCreated={fetchPosts} />}
      
      <div className="posts">
        {posts.map(post => (
          <Post
            key={post.id}
            post={post}
            onLike={handleLike}
            onUnlike={handleUnlike}
          />
        ))}
        
        {posts.length === 0 && (
          <div className="card">
            <h3>¡Bienvenido a la red social! 👋</h3>
            <p>No hay publicaciones aún. ¡Sé el primero en publicar!</p>
            <p><small>O ve a <a href="http://localhost:8000/test/create-sample-data" target="_blank" rel="noopener noreferrer">http://localhost:8000/test/create-sample-data</a> para crear datos de prueba</small></p>
          </div>
        )}
      </div>
    </div>
  );
}

export default Home;
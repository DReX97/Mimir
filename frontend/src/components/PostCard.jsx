// Displays an individual discussion post.
function PostCard({ post, moduleName }) {
    // Convert the database timestamp into a readable date.
    const createdAt = new Date(post.created_at)
        .toLocaleString("en-IE");

    return (
        <article className="post-card">

            <div className="post-meta">
                <span>Student #{post.student_id}</span>

                <time dateTime={post.created_at}>
                    {createdAt}
                </time>
            </div>

            <h3 className="post-title">
                {post.title}
            </h3>

            <p className="post-content">
                {post.content}
            </p>

            <span className="post-module-tag">
                {moduleName}
            </span>

        </article>
    );
}

export default PostCard;

import { useEffect, useState } from "react";

import PostCard from "./PostCard";

import {
    getCoursePosts,
    getModulePosts
} from "../services/postService";


// Displays discussions for a course or selected module.
function PostFeed({ courseId, moduleId, modules }) {
    const [posts, setPosts] = useState(null);
    const [error, setError] = useState("");


    // Retrieve posts for the current discussion space.
    useEffect(() => {
        const controller = new AbortController();

        async function loadPosts() {
            try {
                const data = moduleId !== null
                    ? await getModulePosts(
                        moduleId,
                        controller.signal
                    )
                    : await getCoursePosts(
                        courseId,
                        controller.signal
                    );

                // Ignore results from cancelled requests.
                if (!controller.signal.aborted) {
                    setPosts(data);
                }

            } catch (error) {
                if (!controller.signal.aborted) {
                    setError(error.message);
                }
            }
        }

        loadPosts();

        // Cancel pending requests when leaving the feed.
        return () => controller.abort();

    }, [courseId, moduleId]);


    // Display an error if posts cannot be retrieved.
    if (error) {
        return (
            <p role="alert" className="feed-message">
                Unable to load posts: {error}
            </p>
        );
    }


    // Display a loading message while retrieving posts.
    if (posts === null) {
        return (
            <p role="status" className="feed-message">
                Loading discussions...
            </p>
        );
    }


    // Convert a module ID into its corresponding name.
    function getModuleName(moduleId) {
        if (moduleId === null) {
            return "General Discussion";
        }

        const module = modules.find(
            module => module.id === moduleId
        );

        return module?.name ?? "Unknown Module";
    }


    return (
        <section className="post-feed">

            <h3 className="feed-heading">
                Discussion Feed
            </h3>

            {posts.length === 0 ? (
                <p className="feed-message">
                    No discussions yet. Be the first to create a post.
                </p>
            ) : (
                posts.map(post => (
                    <PostCard
                        key={post.id}
                        post={post}
                        moduleName={getModuleName(post.module_id)}
                    />
                ))
            )}

        </section>
    );
}

export default PostFeed;

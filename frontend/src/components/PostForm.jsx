
import { useState } from "react";


// Reusable form for creating course and module discussions.
function PostForm({
    years,
    selectedModuleId,
    onCreate
}) {
    // Store the values entered by the user.
    const [title, setTitle] = useState("");
    const [content, setContent] = useState("");
    const [moduleId, setModuleId] = useState(
        selectedModuleId ?? ""
    );

    // Track submission status and feedback.
    const [isSubmitting, setIsSubmitting] = useState(false);
    const [error, setError] = useState("");
    const [success, setSuccess] = useState("");


    // Validate and submit the post.
    async function handleSubmit(event) {
        event.preventDefault();

        if (isSubmitting) {
            return;
        }

        setError("");
        setSuccess("");

        // Prevent empty or whitespace-only posts.
        if (!title.trim() || !content.trim()) {
            setError("Please enter a title and content.");
            return;
        }

        setIsSubmitting(true);

        try {
            await onCreate({
                title: title.trim(),
                content: content.trim(),
                module_id: moduleId === ""
                    ? null
                    : Number(moduleId)
            });

            // Clear the form after successful submission.
            setTitle("");
            setContent("");
            setSuccess("Post published successfully.");

        } catch {
            setError(
                "Unable to publish the post. Please try again."
            );

        } finally {
            setIsSubmitting(false);
        }
    }


    return (
        <section className="post-form-panel">

            <h3>Create a post</h3>

            <p className="form-description">
                Ask questions and share knowledge across
                your course.
            </p>

            <form
                className="post-form"
                onSubmit={handleSubmit}
            >

                <label htmlFor="post-title">
                    Post title
                </label>

                <input
                    id="post-title"
                    type="text"
                    value={title}
                    onChange={event =>
                        setTitle(event.target.value)
                    }
                    placeholder="What would you like to share?"
                    maxLength={200}
                    required
                    disabled={isSubmitting}
                />

                <span className="character-count">
                    {title.length}/200
                </span>


                <label htmlFor="post-content">
                    Content
                </label>

                <textarea
                    id="post-content"
                    value={content}
                    onChange={event =>
                        setContent(event.target.value)
                    }
                    placeholder="Share your question or knowledge..."
                    rows={6}
                    maxLength={5000}
                    required
                    disabled={isSubmitting}
                />


                <label htmlFor="post-module">
                    Associate module
                </label>

                <select
                    id="post-module"
                    value={moduleId}
                    onChange={event =>
                        setModuleId(event.target.value)
                    }
                    disabled={isSubmitting}
                >
                    <option value="">
                        General — Shared Course Feed
                    </option>

                    {years.map(year => (
                        <optgroup
                            key={year.id}
                            label={`Year ${year.year_number}`}
                        >
                            {year.modules.map(module => (
                                <option
                                    key={module.id}
                                    value={module.id}
                                >
                                    {module.name}
                                </option>
                            ))}
                        </optgroup>
                    ))}
                </select>


                {error && (
                    <p role="alert" className="form-error">
                        {error}
                    </p>
                )}

                {success && (
                    <p role="status" className="form-success">
                        {success}
                    </p>
                )}


                <button
                    type="submit"
                    className="primary-button"
                    disabled={isSubmitting}
                >
                    {isSubmitting
                        ? "Publishing..."
                        : "Publish Post"}
                </button>

            </form>

        </section>
    );
}

export default PostForm;

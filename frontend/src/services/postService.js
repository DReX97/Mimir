
import { apiRequest } from "./apiClient";


// Retrieve all posts associated with a course.
export function getCoursePosts(courseId, signal) {
    return apiRequest(
        `/courses/${courseId}/posts`,
        { signal }
    );
}


// Retrieve posts associated with a specific module.
export function getModulePosts(moduleId, signal) {
    return apiRequest(
        `/modules/${moduleId}/posts`,
        { signal }
    );
}


// Submit a new discussion post to the backend.
export function createPost(postData) {
    return apiRequest("/posts", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(postData)
    });
}

// Form handling for admission form
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('admissionForm');
    const submitBtn = document.getElementById('submitBtn');
    const backToStreamsBtn = document.getElementById('backToStreams');
    const streamGrid = document.querySelector('.stream-grid');
    const courseSelectionForm = document.getElementById('courseSelection');
    const courseSelect = document.getElementById('course');
    const streamInput = document.getElementById('stream');
    const streamCards = document.querySelectorAll('.stream-card');

    // Function to populate course options
    function populateCourseOptions(streamCard, stream) {
        const courseOptions = streamCard.querySelector('.course-options');
        const coursesList = streamCard.querySelector('.courses-list ul');
        
        // Clear existing options
        courseOptions.innerHTML = '';
        coursesList.innerHTML = '';
        
        // Populate course buttons
        courses[stream].forEach(course => {
            // Add to selection buttons
            const courseBtn = document.createElement('button');
            courseBtn.className = 'course-btn';
            courseBtn.setAttribute('data-course', course);
            courseBtn.textContent = course;
            courseOptions.appendChild(courseBtn);
            
            // Add to list
            const listItem = document.createElement('li');
            listItem.textContent = course;
            coursesList.appendChild(listItem);
        });
    }

    // Add show-courses button handler
    document.querySelectorAll('.show-courses-btn').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.stopPropagation();
            const streamCard = btn.closest('.stream-card');
            const stream = streamCard.dataset.stream;
            
            // Populate courses for this stream
            populateCourseOptions(streamCard, stream);
            
            // Hide all course selections and course lists
            document.querySelectorAll('.course-selection').forEach(sel => sel.style.display = 'none');
            document.querySelectorAll('.courses-list').forEach(list => list.style.display = 'none');
            // Show all courses list for this stream
            streamCard.querySelector('.courses-list').style.display = 'block';
            // Show course selection area for this stream
            streamCard.querySelector('.course-selection').style.display = 'block';
            // Scroll to courses list
            streamCard.querySelector('.courses-list').scrollIntoView({ behavior: 'smooth', block: 'center' });
        });
    });

    // Add 'Begin Application' button handler (if present)
    document.querySelectorAll('.begin-application-btn').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.stopPropagation();
            const streamCard = btn.closest('.stream-card');
            // Hide all course selections and course lists
            document.querySelectorAll('.course-selection').forEach(sel => sel.style.display = 'none');
            document.querySelectorAll('.courses-list').forEach(list => list.style.display = 'none');
            // Show all courses list for this stream
            streamCard.querySelector('.courses-list').style.display = 'block';
            // Show course selection area for this stream
            streamCard.querySelector('.course-selection').style.display = 'block';
            // Scroll to course selection
            streamCard.querySelector('.course-selection').scrollIntoView({ behavior: 'smooth', block: 'center' });
        });
    });

    // Course options for each stream
    const courses = {
        Arts: [
            'Bachelor of Arts (B.A.)',
            'Master of Arts (M.A.)',
            'Economics',
            'English',
            'Geography',
            'Hindi',
            'History',
            'Marathi',
            'Psychology',
            'Political Science',
            'Sanskrit',
            'Journalism and Mass Communication'
        ],
        Science: [
            'Bachelor of Science (B.Sc.)',
            'Master of Science (M.Sc.)',
            'BCA (Computer Applications)',
            'Computer Science',
            'Biotechnology',
            'Botany',
            'Chemistry',
            'Electronics',
            'Mathematics',
            'Microbiology',
            'Physics'
        ]
    };

    // Handle stream card clicks (make entire card clickable)
    streamCards.forEach(card => {
        card.addEventListener('click', function(e) {
            // Don't trigger if clicking on course buttons
            if (e.target.classList.contains('course-btn') || e.target.closest('.course-btn')) {
                return;
            }

            const stream = this.dataset.stream;

            // Remove selected class from all cards
            streamCards.forEach(c => c.classList.remove('selected'));

            // Add selected class to clicked card
            this.classList.add('selected');

            // Scroll to the card
            this.scrollIntoView({ behavior: 'smooth', block: 'center' });
        });
    });

    // Handle course button clicks
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('course-btn')) {
            const courseBtn = e.target;
            const course = courseBtn.dataset.course;
            const streamCard = courseBtn.closest('.stream-card');
            const stream = streamCard.dataset.stream;

            // Toggle selection
            courseBtn.classList.toggle('selected');

            // Check if any courses are selected in this stream
            const selectedCourses = streamCard.querySelectorAll('.course-btn.selected');
            const proceedBtn = streamCard.querySelector('.proceed-btn');

            if (selectedCourses.length > 0) {
                proceedBtn.style.display = 'block';
            } else {
                proceedBtn.style.display = 'none';
            }
        }
    });

    // Handle proceed to application button
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('proceed-btn')) {
            const proceedBtn = e.target;
            const streamCard = proceedBtn.closest('.stream-card');
            const stream = streamCard.dataset.stream;
            const selectedCourseBtns = streamCard.querySelectorAll('.course-btn.selected');
            const selectedCourses = Array.from(selectedCourseBtns).map(btn => btn.dataset.course);

            // Set hidden inputs
            streamInput.value = stream;
            document.getElementById('selectedCourses').value = JSON.stringify(selectedCourses);

            // Populate course select dropdown
            const courseSelect = document.getElementById('course');
            courseSelect.innerHTML = '<option value="">Select Course</option>';
            selectedCourses.forEach(course => {
                const option = document.createElement('option');
                option.value = course;
                option.textContent = course;
                courseSelect.appendChild(option);
            });

            // Hide stream grid and show course selection form
            streamGrid.style.display = 'none';
            courseSelectionForm.style.display = 'block';

            // Scroll to form
            courseSelectionForm.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });

    // Handle back to streams button
    backToStreamsBtn.addEventListener('click', function() {
        // Hide course selection form and show stream grid
        courseSelectionForm.style.display = 'none';
        streamGrid.style.display = 'grid';

        // Reset stream selection
        streamCards.forEach(card => card.classList.remove('selected'));

        // Remove selected class from course buttons
        document.querySelectorAll('.course-btn').forEach(btn => btn.classList.remove('selected'));

        // Hide all proceed buttons
        document.querySelectorAll('.proceed-btn').forEach(btn => btn.style.display = 'none');

        // Reset form inputs
        streamInput.value = '';
        document.getElementById('selectedCourses').value = '';

        // Scroll to top
        streamGrid.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });

    form.addEventListener('submit', function(e) {
        e.preventDefault();

        // Basic validation
        const requiredFields = form.querySelectorAll('[required]');
        let isValid = true;

        requiredFields.forEach(field => {
            if (!field.value.trim()) {
                field.style.borderColor = 'var(--error)';
                isValid = false;
            } else {
                field.style.borderColor = 'var(--border)';
            }
        });

        // Check if stream is selected
        if (!streamInput.value) {
            alert('Please select a stream and courses first.');
            streamGrid.scrollIntoView({ behavior: 'smooth', block: 'start' });
            isValid = false;
        }

        if (!isValid) {
            alert('Please fill in all required fields.');
            return;
        }

        // Simulate form submission
        submitBtn.disabled = true;
        submitBtn.textContent = 'Submitting...';

        // Collect form data
        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());

        // Parse selected courses
        data.selectedCourses = JSON.parse(data.selectedCourses);

        // Store in localStorage for demo purposes
        const studentId = 'STU' + Date.now();
        data.studentId = studentId;
        data.submittedAt = new Date().toISOString();

        localStorage.setItem('studentApplication_' + studentId, JSON.stringify(data));

        // Show success message
        setTimeout(() => {
            alert(`Application submitted successfully!\nStudent ID: ${studentId}\nStream: ${data.stream}\nSelected Courses: ${data.selectedCourses.join(', ')}\n\nYour application has been saved locally.`);
            form.reset();
            submitBtn.disabled = false;
            submitBtn.textContent = 'Submit Application';

            // Reset to stream selection
            courseSelectionForm.style.display = 'none';
            streamGrid.style.display = 'grid';
            streamCards.forEach(card => card.classList.remove('selected'));

            // Remove selected class from course buttons
            document.querySelectorAll('.course-btn').forEach(btn => btn.classList.remove('selected'));

            // Hide all proceed buttons
            document.querySelectorAll('.proceed-btn').forEach(btn => btn.style.display = 'none');

            // Reset form inputs
            streamInput.value = '';
            document.getElementById('selectedCourses').value = '';
        }, 1000);
    });

    // Real-time validation feedback
    const inputs = form.querySelectorAll('input, select, textarea');
    inputs.forEach(input => {
        input.addEventListener('input', function() {
            if (this.hasAttribute('required') && this.value.trim()) {
                this.style.borderColor = 'var(--border)';
            }
        });
    });
});

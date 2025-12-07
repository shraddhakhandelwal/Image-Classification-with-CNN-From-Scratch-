/**
 * Interactive JavaScript for CNN Image Classification Dashboard
 */

// Smooth scrolling for navigation links
document.addEventListener('DOMContentLoaded', function() {
    
    // Navigation link active state
    const navLinks = document.querySelectorAll('.nav-link');
    const sections = document.querySelectorAll('.section');
    
    // Update active nav link on scroll
    function updateActiveNavLink() {
        let current = '';
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.clientHeight;
            if (window.pageYOffset >= sectionTop - 200) {
                current = section.getAttribute('id');
            }
        });
        
        navLinks.forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href').slice(1) === current) {
                link.classList.add('active');
            }
        });
    }
    
    // Scroll event listener
    window.addEventListener('scroll', updateActiveNavLink);
    
    // Smooth scroll on nav link click
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            const targetSection = document.querySelector(targetId);
            
            if (targetSection) {
                const offsetTop = targetSection.offsetTop - 70;
                window.scrollTo({
                    top: offsetTop,
                    behavior: 'smooth'
                });
            }
        });
    });
    
    // Animate accuracy bars on scroll into view
    const accuracyBars = document.querySelectorAll('.bar-fill');
    
    const observerOptions = {
        threshold: 0.5,
        rootMargin: '0px 0px -100px 0px'
    };
    
    const barObserver = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.width = entry.target.getAttribute('data-width') || entry.target.style.width;
                barObserver.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    accuracyBars.forEach(bar => {
        const width = bar.style.width;
        bar.setAttribute('data-width', width);
        bar.style.width = '0%';
        barObserver.observe(bar);
    });
    
    // Animate metric cards on scroll
    const metricCards = document.querySelectorAll('.metric-card');
    
    const metricObserver = new IntersectionObserver(function(entries) {
        entries.forEach((entry, index) => {
            if (entry.isIntersecting) {
                setTimeout(() => {
                    entry.target.style.animation = 'fadeIn 0.6s ease-out forwards';
                }, index * 100);
                metricObserver.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    metricCards.forEach(card => {
        card.style.opacity = '0';
        metricObserver.observe(card);
    });
    
    // Add hover effects to cards
    const cards = document.querySelectorAll('.card');
    
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.boxShadow = '0 20px 40px rgba(0, 0, 0, 0.2)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.boxShadow = '0 10px 15px rgba(0, 0, 0, 0.1)';
        });
    });
    
    // Counter animation for metric values
    function animateCounter(element, start, end, duration) {
        let startTime = null;
        const isPercentage = element.textContent.includes('%');
        const isDecimal = element.textContent.includes('.');
        
        function animate(currentTime) {
            if (!startTime) startTime = currentTime;
            const progress = (currentTime - startTime) / duration;
            
            if (progress < 1) {
                const value = start + (end - start) * easeOutQuad(progress);
                if (isPercentage) {
                    element.textContent = value.toFixed(1) + '%';
                } else if (isDecimal) {
                    element.textContent = value.toFixed(2);
                } else {
                    element.textContent = Math.floor(value);
                }
                requestAnimationFrame(animate);
            } else {
                if (isPercentage) {
                    element.textContent = end.toFixed(1) + '%';
                } else if (isDecimal) {
                    element.textContent = end.toFixed(2);
                } else {
                    element.textContent = end;
                }
            }
        }
        
        requestAnimationFrame(animate);
    }
    
    function easeOutQuad(t) {
        return t * (2 - t);
    }
    
    // Animate metric values when they come into view
    const metricValues = document.querySelectorAll('.metric-value');
    
    const valueObserver = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const element = entry.target;
                const text = element.textContent;
                const value = parseFloat(text.replace('%', ''));
                
                animateCounter(element, 0, value, 1500);
                valueObserver.unobserve(element);
            }
        });
    }, observerOptions);
    
    metricValues.forEach(value => {
        valueObserver.observe(value);
    });
    
    // Add ripple effect to buttons and badges
    const badges = document.querySelectorAll('.badge');
    
    badges.forEach(badge => {
        badge.addEventListener('click', function(e) {
            const ripple = document.createElement('span');
            ripple.classList.add('ripple');
            this.appendChild(ripple);
            
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            const x = e.clientX - rect.left - size / 2;
            const y = e.clientY - rect.top - size / 2;
            
            ripple.style.width = ripple.style.height = size + 'px';
            ripple.style.left = x + 'px';
            ripple.style.top = y + 'px';
            
            setTimeout(() => ripple.remove(), 600);
        });
    });
    
    // Print functionality
    window.printResults = function() {
        window.print();
    };
    
    // Export data functionality (placeholder)
    window.exportData = function() {
        console.log('Export functionality would be implemented here');
        alert('Export feature: This would download training results as JSON/CSV');
    };
    
    // Load results from JSON (if available)
    async function loadResults() {
        try {
            const response = await fetch('../results/results_summary.json');
            if (response.ok) {
                const data = await response.json();
                console.log('Loaded results:', data);
                // Update UI with actual results
                updateUIWithResults(data);
            }
        } catch (error) {
            console.log('Results file not found, using placeholder values');
        }
    }
    
    function updateUIWithResults(data) {
        // Update test metrics if available
        if (data.test_performance) {
            const accuracy = data.test_performance.accuracy * 100;
            const precision = data.test_performance.precision;
            const recall = data.test_performance.recall;
            const f1 = data.test_performance.f1_score;
            
            // Update metric cards
            const metricCards = document.querySelectorAll('.metric-card');
            if (metricCards[2]) {
                metricCards[2].querySelector('.metric-value').textContent = accuracy.toFixed(1) + '%';
            }
            if (metricCards[3]) {
                metricCards[3].querySelector('.metric-value').textContent = f1.toFixed(2);
            }
        }
        
        // Update per-class accuracy bars if available
        if (data.per_class_accuracy) {
            const accuracyBars = document.querySelectorAll('.accuracy-bar-item');
            const classes = Object.keys(data.per_class_accuracy);
            
            classes.forEach((className, index) => {
                if (accuracyBars[index]) {
                    const accuracy = data.per_class_accuracy[className] * 100;
                    const barFill = accuracyBars[index].querySelector('.bar-fill');
                    if (barFill) {
                        barFill.style.width = accuracy + '%';
                        barFill.textContent = accuracy.toFixed(0) + '%';
                    }
                }
            });
        }
    }
    
    // Try to load results on page load
    loadResults();
    
    // Add parallax effect to header
    window.addEventListener('scroll', function() {
        const scrolled = window.pageYOffset;
        const header = document.querySelector('.header');
        if (header) {
            header.style.transform = `translateY(${scrolled * 0.5}px)`;
            header.style.opacity = 1 - scrolled / 500;
        }
    });
    
    // Console welcome message
    console.log('%c🧠 CNN Image Classification Dashboard', 'color: #2563eb; font-size: 20px; font-weight: bold;');
    console.log('%cBuilt with TensorFlow & Keras', 'color: #7c3aed; font-size: 14px;');
    console.log('%cCustom CNN trained from scratch on CIFAR-10', 'color: #10b981; font-size: 12px;');
    
});

// Ripple effect CSS (injected dynamically)
const style = document.createElement('style');
style.textContent = `
    .badge {
        position: relative;
        overflow: hidden;
        cursor: pointer;
    }
    
    .ripple {
        position: absolute;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.6);
        transform: scale(0);
        animation: ripple-animation 0.6s ease-out;
        pointer-events: none;
    }
    
    @keyframes ripple-animation {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

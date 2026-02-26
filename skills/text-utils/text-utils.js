/**
 * Text Utils Skill - JavaScript Implementation
 * Text manipulation and analysis utilities.
 */

function uppercase(text) {
    return text ? text.toUpperCase() : '';
}

function lowercase(text) {
    return text ? text.toLowerCase() : '';
}

function capitalize(text) {
    if (!text) return '';
    return text.replace(/\b\w/g, c => c.toUpperCase());
}

function reverse(text) {
    return text ? text.split('').reverse().join('') : '';
}

function count(text) {
    if (!text) {
        return { characters: 0, words: 0, lines: 0 };
    }
    return {
        characters: text.length,
        words: text.trim().split(/\s+/).filter(w => w).length,
        lines: text.split('\n').length
    };
}

function truncate(text, maxLength = 50, suffix = '...') {
    if (!text || text.length <= maxLength) {
        return text;
    }
    return text.substring(0, maxLength - suffix.length) + suffix;
}

function slugify(text) {
    if (!text) return '';
    return text
        .toLowerCase()
        .replace(/[^\w\s-]/g, '')
        .replace(/\s+/g, '-')
        .replace(/-+/g, '-')
        .trim();
}

function extractEmails(text) {
    if (!text) return [];
    const emailRegex = /[\w.-]+@[\w.-]+\.\w+/g;
    return text.match(emailRegex) || [];
}

/**
 * Main entry point for the text-utils skill.
 *
 * @param {Object} params - Parameters object
 * @param {string} params.operation - The operation to perform
 * @param {string} params.text - The text to process
 * @param {number} [params.maxLength] - Optional max length for truncate
 * @param {string} [params.suffix] - Optional suffix for truncate
 * @returns {Object} Result of the operation
 */
function run(params) {
    const { operation, text, maxLength, suffix } = params;

    if (!operation) {
        return {
            error: 'No operation specified',
            available_operations: [
                'uppercase', 'lowercase', 'capitalize', 'reverse',
                'count', 'truncate', 'slugify', 'extract-emails'
            ]
        };
    }

    const operations = {
        'uppercase': uppercase,
        'lowercase': lowercase,
        'capitalize': capitalize,
        'reverse': reverse,
        'count': count,
        'truncate': (t) => truncate(t, maxLength, suffix),
        'slugify': slugify,
        'extract-emails': extractEmails
    };

    if (!(operation in operations)) {
        return {
            error: `Unknown operation: ${operation}`,
            available_operations: Object.keys(operations)
        };
    }

    try {
        const func = operations[operation];
        const result = func(text);
        return {
            operation: operation,
            result: result
        };
    } catch (e) {
        return {
            error: e.message,
            operation: operation
        };
    }
}

function main() {
    return {
        name: 'text-utils',
        version: '1.0.0',
        test: uppercase('hello world')
    };
}

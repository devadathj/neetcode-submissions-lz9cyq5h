-- Write your query below

SELECT student_id, exam_id, score
FROM (
    SELECT student_id, exam_id, score,
        ROW_NUMBER() OVER(
            PARTITION BY student_id
            ORDER BY score DESC, exam_id ASC
        ) AS rownumber
    FROM exam_results
) dummy
WHERE rownumber = 1
ORDER BY student_id
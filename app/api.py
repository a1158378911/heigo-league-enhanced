"""
HEIGO 联赛 - API 接口（支持批量操作、导入导出）
"""
import io
import csv
from flask import Blueprint, jsonify, request, send_file
from flask_login import login_required
from app import db
from app.models import Coach, Comment, RATING_ORDER

api_bp = Blueprint('api', __name__, url_prefix='/api')


# ==================== 批量操作 API ====================

@api_bp.route('/coaches/bulk-update', methods=['POST'])
@login_required
def bulk_update_coaches():
    """批量更新教练信息"""
    data = request.get_json()
    coach_ids = data.get('ids', [])
    updates = data.get('updates', {})
    
    if not coach_ids:
        return jsonify({'success': False, 'error': '未选择教练'}), 400
    
    count = 0
    for coach_id in coach_ids:
        coach = Coach.query.get(coach_id)
        if coach:
            # 可更新的字段
            if 'league_level' in updates:
                coach.league_level = updates['league_level']
            if 'rating' in updates:
                coach.rating = updates['rating']
            if 'stars' in updates:
                coach.stars = updates['stars']
            count += 1
    
    db.session.commit()
    return jsonify({'success': True, 'updated': count})


@api_bp.route('/coaches/bulk-delete', methods=['POST'])
@login_required
def bulk_delete_coaches():
    """批量删除教练"""
    data = request.get_json()
    coach_ids = data.get('ids', [])
    
    if not coach_ids:
        return jsonify({'success': False, 'error': '未选择教练'}), 400
    
    count = 0
    for coach_id in coach_ids:
        coach = Coach.query.get(coach_id)
        if coach:
            # 删除关联评论
            Comment.query.filter_by(coach_id=coach_id).delete()
            db.session.delete(coach)
            count += 1
    
    db.session.commit()
    return jsonify({'success': True, 'deleted': count})


# ==================== 数据导入导出 API ====================

@api_bp.route('/coaches/export', methods=['GET'])
@login_required
def export_coaches():
    """导出教练数据为 CSV"""
    coaches = Coach.query.all()
    
    # 创建 CSV
    output = io.StringIO()
    writer = csv.writer(output)
    
    # 表头
    writer.writerow([
        'ID', '游戏 ID', '俱乐部', '联赛级别', '加入时间',
        '论坛 ID', '职业生涯', '评级', '星级', '荣誉', '座右铭'
    ])
    
    # 数据
    for coach in coaches:
        writer.writerow([
            coach.id,
            coach.game_id,
            coach.club_name,
            coach.league_level,
            coach.join_date,
            coach.forum_id,
            coach.career,
            coach.rating,
            coach.stars,
            coach.honors,
            coach.motto
        ])
    
    # 返回文件
    output.seek(0)
    return send_file(
        io.BytesIO(output.getvalue().encode('utf-8-sig')),
        mimetype='text/csv',
        as_attachment=True,
        download_name='heigo_coaches.csv'
    )


@api_bp.route('/coaches/import', methods=['POST'])
@login_required
def import_coaches():
    """从 CSV 导入教练数据"""
    if 'file' not in request.files:
        return jsonify({'success': False, 'error': '未选择文件'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'success': False, 'error': '文件名为空'}), 400
    
    if not file.filename.endswith('.csv'):
        return jsonify({'success': False, 'error': '请上传 CSV 文件'}), 400
    
    try:
        # 读取 CSV
        stream = io.StringIO(file.stream.read().decode('utf-8'))
        reader = csv.DictReader(stream)
        
        imported = 0
        updated = 0
        errors = []
        
        for row_num, row in enumerate(reader, start=2):
            try:
                # 检查是否已存在（根据游戏 ID）
                existing = Coach.query.filter_by(game_id=row.get('游戏 ID', '')).first()
                
                if existing:
                    # 更新现有记录
                    existing.club_name = row.get('俱乐部', existing.club_name)
                    existing.league_level = row.get('联赛级别', existing.league_level)
                    existing.join_date = row.get('加入时间', existing.join_date)
                    existing.forum_id = row.get('论坛 ID', existing.forum_id)
                    existing.career = row.get('职业生涯', existing.career)
                    existing.rating = row.get('评级', existing.rating)
                    existing.stars = int(row.get('星级', existing.stars))
                    existing.honors = row.get('荣誉', existing.honors)
                    existing.motto = row.get('座右铭', existing.motto)
                    updated += 1
                else:
                    # 创建新记录
                    coach = Coach(
                        game_id=row.get('游戏 ID', ''),
                        club_name=row.get('俱乐部', ''),
                        league_level=row.get('联赛级别', '甲级'),
                        join_date=row.get('加入时间', ''),
                        forum_id=row.get('论坛 ID', ''),
                        career=row.get('职业生涯', ''),
                        rating=row.get('评级', 'C'),
                        stars=int(row.get('星级', 1)),
                        honors=row.get('荣誉', ''),
                        motto=row.get('座右铭', '')
                    )
                    db.session.add(coach)
                    imported += 1
                
            except Exception as e:
                errors.append(f'行{row_num}: {str(e)}')
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'imported': imported,
            'updated': updated,
            'errors': errors[:10]  # 最多返回 10 个错误
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': f'导入失败：{str(e)}'}), 500


# ==================== 统计 API ====================

@api_bp.route('/stats/summary', methods=['GET'])
@login_required
def get_stats_summary():
    """获取统计数据摘要"""
    total_coaches = Coach.query.count()
    total_comments = Comment.query.count()
    
    level_stats = {}
    for level in ['超级', '甲级', '乙级']:
        level_stats[level] = Coach.query.filter_by(league_level=level).count()
    
    rating_stats = {}
    for rating in ['S', 'A', 'B', 'C']:
        rating_stats[rating] = Coach.query.filter_by(rating=rating).count()
    
    return jsonify({
        'total_coaches': total_coaches,
        'total_comments': total_comments,
        'level_stats': level_stats,
        'rating_stats': rating_stats
    })


# ==================== 快捷操作 API ====================

@api_bp.route('/coaches/<int:coach_id>/quick-rating', methods=['POST'])
@login_required
def quick_update_rating(coach_id):
    """快捷更新评级"""
    coach = Coach.query.get_or_404(coach_id)
    data = request.get_json()
    
    rating = data.get('rating')
    stars = data.get('stars')
    
    if rating and rating in RATING_ORDER:
        coach.rating = rating
    if stars and 1 <= stars <= 5:
        coach.stars = stars
    
    db.session.commit()
    return jsonify({
        'success': True,
        'rating_display': coach.rating_display,
        'stars_display': coach.stars_display
    })
